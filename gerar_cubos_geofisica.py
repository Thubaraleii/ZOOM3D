"""Cubinhos de geofísica de detalhe (setores Central, Norte e Sul) sobre o relevo do modelo 3D.

Lê os mapas de cor em `0_ORGANIZADO\\02_Dados_GIS_Base\\Geofisica_Organizada` (SÓ LEITURA; nada é movido nem alterado),
reprojeta cada imagem para UTM 22S (EPSG:31982), tira o fundo branco/transparente e grava um HTML único por setor em
`cubos\\geof_<setor>.html` (three.js servido de `cubos\\vendor\\three`, sem rede).

O que NÃO é: os arquivos são imagens coloridas (GeoTIFF RGB) com a barra de cores ao lado; os valores numéricos não vieram.
A escala de cada setor é própria. Não há geofísica nem geologia em profundidade: o volume abaixo do relevo é só forma.
O arquivo `Taio_Sul_Sinal_Mag_fromKMZ.tif` (versão em EPSG:4326 sem barra de cores) não é usado.

Uso:  python gerar_cubos_geofisica.py [central|norte|sul ...]
"""
import base64
import io
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import rasterio
from PIL import Image
from rasterio.enums import Resampling
from rasterio.transform import from_origin
from rasterio.warp import reproject, transform_bounds
from scipy import ndimage
from scipy.interpolate import griddata

Image.MAX_IMAGE_PIXELS = None
AQUI = Path(__file__).parent
MESTRADO = AQUI.parent.parent
sys.path.insert(0, str(MESTRADO / "4_GIT_TPS" / "mod3d"))
import gerar_visualizador_3d as v  # noqa: E402  (so para achar o relevo: v.TOPO_NPY)
sys.path.insert(0, str(AQUI))
import tps_i18n  # noqa: E402  (botao EN/Hub/informacao, copia da pasta _i18n)

GEOF = MESTRADO / "0_ORGANIZADO" / "02_Dados_GIS_Base" / "Geofisica_Organizada"
SAIDA = AQUI / "cubos"
REGIONAL = GEOF / "Regional" / "Regional_Tilt_AGG_mag_4012.tif"   # Tilt da magnetometria aerea (AGG): imagem RGBA, sem barra de cores
CRS = "EPSG:31982"
TEX_MAX = 2048          # maior lado da textura (px)
GRADE_MAX = 480         # maior lado da grade do relevo (vertices)

SETORES = {
    "central": dict(nome="Central", pasta="Central", prefixo="Taio_Central", link_rotulo="Horst e Domínio sul", link="../horst_3d_taio.html"),
    "norte": dict(nome="Norte", pasta="Norte", prefixo="Taio_Norte", link_rotulo="Zoom 3D (Bela Vista)", link="../zooms_3d_taio.html"),
    "sul": dict(nome="Sul", pasta="Sul", prefixo="Taio_Sul", link_rotulo="Horst e Domínio sul", link="../horst_3d_taio.html"),
}
PRODUTOS = [("mag", "Magnetometria", "Mag", "campo magnético, em nT (ver a barra)"),
            ("sa", "Sinal analítico", "Sinal_Analitico", "amplitude do sinal analítico (unidade na barra)")]


def png_b64(img, **kw):
    b = io.BytesIO(); img.save(b, "PNG", optimize=True, **kw)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def webp_b64(img, q=88):
    b = io.BytesIO(); img.save(b, "WEBP", quality=q, method=4)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


def ler_mapa(caminho):
    """Lê o GeoTIFF colorido, tira o fundo e devolve (rgba uint8 em UTM 22S, extensão (x0,y0,x1,y1))."""
    with rasterio.open(caminho) as r:
        a = r.read().astype("float32")               # (bandas, h, w)
        if r.count >= 4:
            alfa = a[3] > 127
        else:
            alfa = a[:3].min(axis=0) < 252           # branco puro = fora da área medida
        x0, y0, x1, y1 = transform_bounds(r.crs, CRS, *r.bounds)
        res_nat = (x1 - x0) / r.width                # metros por pixel de origem (aprox.)
        res = max((x1 - x0) / TEX_MAX, (y1 - y0) / TEX_MAX, res_nat)
        fator = max(1, int(np.ceil(res / res_nat)))
        alfa = ndimage.binary_erosion(alfa, iterations=fator + 1)   # tira a franja clara do contorno
        w, h = int(np.ceil((x1 - x0) / res)), int(np.ceil((y1 - y0) / res))
        dst_tr = from_origin(x0, y1, res, res)
        pm = np.stack([a[0] * alfa, a[1] * alfa, a[2] * alfa, alfa * 255.0]).astype("float32")   # cor pre-multiplicada
        out = np.zeros((4, h, w), "float32")
        for b in range(4):
            reproject(pm[b], out[b], src_transform=r.transform, src_crs=r.crs, dst_transform=dst_tr, dst_crs=CRS,
                      resampling=Resampling.average)
        al = out[3] / 255.0
        rgb = np.where(al > 0.02, out[:3] / np.maximum(al, 1e-6), 0)     # desfaz a pre-multiplicacao (volta a 0..255)
        rgba = np.dstack([rgb.transpose(1, 2, 0), al * 255]).clip(0, 255).astype("uint8")
        # 1 px transparente em volta, para a textura nao repetir a borda
        rgba = np.pad(rgba, ((1, 1), (1, 1), (0, 0)))
        ext = (x0 - res, y0 - res, x1 + res, y1 + res)
        return rgba, ext


def recorte_regional(caminho, bbox, margem=150.0, lado_max=1024):
    """Recorta o mapa regional (Tilt) na area do cubo (+ margem), em UTM 22S, bilinear sobre cor pre-multiplicada.
    Devolve (rgba uint8, extensao, fracao de pixels com dado)."""
    x0, y0, x1, y1 = bbox[0] - margem, bbox[1] - margem, bbox[2] + margem, bbox[3] + margem
    res = max(x1 - x0, y1 - y0) / lado_max
    w, h = int(np.ceil((x1 - x0) / res)), int(np.ceil((y1 - y0) / res))
    dst_tr = from_origin(x0, y1, res, res)
    with rasterio.open(caminho) as r:
        a = r.read().astype("float32")
        alfa = (a[3] > 127) if r.count >= 4 else np.ones(a.shape[1:], bool)
        pm = np.stack([a[0] * alfa, a[1] * alfa, a[2] * alfa, alfa * 255.0]).astype("float32")
        out = np.zeros((4, h, w), "float32")
        for b in range(4):
            reproject(pm[b], out[b], src_transform=r.transform, src_crs=r.crs, dst_transform=dst_tr, dst_crs=CRS, resampling=Resampling.bilinear)
    al = out[3] / 255.0
    rgb = np.where(al > 0.02, out[:3] / np.maximum(al, 1e-6), 0)
    rgba = np.dstack([rgb.transpose(1, 2, 0), al * 255]).clip(0, 255).astype("uint8")
    rgba = np.pad(rgba, ((1, 1), (1, 1), (0, 0)))
    return rgba, (x0 - res, y0 - res, x1 + res, y1 + res), float((al > 0.5).mean())


def barra_cores(caminho, altura=340):
    im = Image.open(caminho).convert("RGB")
    a = np.array(im); nao_branco = np.where(a.min(axis=2) < 245)
    if nao_branco[0].size:
        im = im.crop((max(nao_branco[1].min() - 4, 0), max(nao_branco[0].min() - 4, 0), nao_branco[1].max() + 5, nao_branco[0].max() + 5))
    w = round(im.width * altura / im.height)
    return png_b64(im.resize((w, altura), Image.LANCZOS).quantize(64).convert("RGB"))


def gerar(chave, cfg, xyz):
    pasta = GEOF / cfg["pasta"]
    prods, exts = [], []
    for pid, rotulo, sufixo, unid in PRODUTOS:
        tif = pasta / f"{cfg['prefixo']}_{sufixo}.tif"
        barra = pasta / f"{cfg['prefixo']}_{sufixo}_Colourbar.tif"
        rgba, ext = ler_mapa(tif)
        print(f"  {tif.name}: textura {rgba.shape[1]}x{rgba.shape[0]}, extensão UTM {[round(e) for e in ext]}")
        exts.append(ext)
        prods.append(dict(id=pid, rotulo=rotulo, unidade=unid, extent=[round(e, 2) for e in ext],
                          img=webp_b64(Image.fromarray(rgba, "RGBA")), barra=barra_cores(barra)))
    x0, y0 = min(e[0] for e in exts), min(e[1] for e in exts)
    x1, y1 = max(e[2] for e in exts), max(e[3] for e in exts)
    L = max(x1 - x0, y1 - y0)
    n = min(GRADE_MAX, int(np.ceil(L / 5)))
    nx, ny = (n, max(int(n * (y1 - y0) / (x1 - x0)), 20)) if (x1 - x0) >= (y1 - y0) else (max(int(n * (x1 - x0) / (y1 - y0)), 20), n)
    gx, gy = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny))
    m = (xyz[:, 0] > x0 - 600) & (xyz[:, 0] < x1 + 600) & (xyz[:, 1] > y0 - 600) & (xyz[:, 1] < y1 + 600)
    pts = xyz[m]
    gz = griddata(pts[:, :2], pts[:, 2], (gx, gy), method="linear")
    gz = np.where(np.isnan(gz), griddata(pts[:, :2], pts[:, 2], (gx, gy), method="nearest"), gz).astype("<f4")
    zmin, zmax = float(gz.min()), float(gz.max())
    zbase = zmin - max(30.0, 0.5 * (zmax - zmin))
    info = (f"{cfg['nome']} · {round(x1 - x0)} × {round(y1 - y0)} m · relevo de {zmin:.0f} a {zmax:.0f} m · "
            f"grade do relevo de {(x1 - x0) / (nx - 1):.0f} m (o relevo do modelo é mais grosseiro que os mapas de geofísica). "
            "Fonte dos mapas: arquivos em Geofisica_Organizada; origem e processamento a confirmar.")
    print(f"{chave}: bbox {[round(c) for c in (x0, y0, x1, y1)]}, grade {nx}x{ny}, z {zmin:.0f}-{zmax:.0f} m, {len(pts)} pontos de relevo")
    reg = None
    if REGIONAL.exists():
        rgba_r, ext_r, frac = recorte_regional(REGIONAL, (x0, y0, x1, y1))
        print(f"  regional (Tilt): recorte {rgba_r.shape[1]}x{rgba_r.shape[0]}, {frac * 100:.0f}% do recorte com dado")
        reg = dict(extent=[round(e, 2) for e in ext_r], img=webp_b64(Image.fromarray(rgba_r, "RGBA"), q=85), cobertura=round(frac, 3))
    return dict(chave=chave, regional=reg, bbox=[round(c, 2) for c in (x0, y0, x1, y1)], nx=nx, ny=ny, zmin=zmin, zmax=zmax, zbase=zbase,
                z=base64.b64encode(gz.tobytes()).decode(), produtos=prods, info_html=info)


def main():
    SAIDA.mkdir(exist_ok=True)
    vend = SAIDA / "vendor" / "three"
    if not vend.exists():
        shutil.copytree(AQUI.parent / "_vendor" / "three", vend)       # three.js 0.169.0 (MIT), mesma copia dos outros modelos
    tpl = (AQUI / "cubo_geofisica.template.html").read_text(encoding="utf-8")
    css = (AQUI.parent / "_ux" / "ux_cores_g.css").read_text(encoding="utf-8")
    xyz = np.load(v.TOPO_NPY)
    for chave in (sys.argv[1:] or SETORES):
        cfg = SETORES[chave]
        d = gerar(chave, cfg, xyz)
        html = (tpl.replace("/*UX_CORES*/", css).replace("{{TITULO}}", f"Geofísica · Setor {cfg['nome']}").replace("{{SETOR}}", f"Setor {cfg['nome']}")
                .replace("{{LINK_ZOOM}}", cfg["link"]).replace("{{ROTULO_LINK}}", cfg["link_rotulo"])
                .replace("{{DADOS}}", json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")))
        arq = SAIDA / f"geof_{chave}.html"
        arq.write_text(html, encoding="utf-8")
        tps_i18n.injetar(arq, css="#barra{padding-right:240px}")
        print("  ->", arq, round(arq.stat().st_size / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
