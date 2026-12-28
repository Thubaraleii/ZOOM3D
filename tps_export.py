"""Exportar figura (PNG com legenda) para as telas do projeto Taio Plumbing System.

Uso: nao precisa chamar direto. tps_i18n.injetar() chama tps_export.injetar() no fim, se este arquivo estiver na mesma pasta.

O bloco injetado e autonomo (CSS + JS). Ele:
  - acha a cena principal da tela (o maior grafico Plotly visivel, 3D ou 2D); se nao houver uma cena que ocupe boa parte
    da janela (hub, dashboard com varios graficos pequenos, mapa Leaflet), nao mostra o botao;
  - le a legenda como ela esta na tela agora (legenda HTML `#ux-legenda`, so os itens ligados, ou a legenda do Plotly) e a
    redesenha numa coluna ao lado da imagem: titulo, itens com a forma do simbolo, rodape com autoria e data;
  - baixa um PNG (2x para texto/slides, 4x para publicacao) ou so a cena, sem legenda.
Nada depende de rede. Idempotente: regravar substitui o bloco anterior.
"""
import json
import re
from pathlib import Path

INI, FIM = "<!--tps-export-->", "<!--/tps-export-->"
INI_H, FIM_H = "<!--tps-export-head-->", "<!--/tps-export-head-->"
HEAD_JS = ("(function(){var g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,a){"
           "if(t==='webgl'||t==='webgl2'||t==='experimental-webgl'){a=Object.assign({},a,{preserveDrawingBuffer:true});}"
           "return g.call(this,t,a);};})();")

JS = r"""
(function () {
  'use strict';
  var CFG = __CFG__;
  var AUTOR = 'Afonso Henrique de Jesus';
  var TXT = {
    pt: { botao: 'Exportar', menu: 'Exportar figura', f2: 'PNG com legenda', f2d: 'tamanho da tela × 2', f4: 'PNG com legenda — publicação', f4d: 'tamanho da tela × 4 (limite 9000 px)',
          f1: 'PNG com legenda', f1d: 'tamanho da tela', so: 'PNG só da cena', sod: 'sem legenda, × 2', sodc: 'sem legenda, tamanho da tela', gerando: 'Gerando a figura…', erro: 'Não foi possível gerar a figura.', legenda: 'Legenda', sem: 'Sem itens de legenda ligados.', credito: 'Taió Plumbing System · ' },
    en: { botao: 'Export', menu: 'Export figure', f2: 'PNG with legend', f2d: 'screen size × 2', f4: 'PNG with legend — publication', f4d: 'screen size × 4 (9000 px cap)',
          f1: 'PNG with legend', f1d: 'screen size', so: 'Scene-only PNG', sod: 'no legend, × 2', sodc: 'no legend, screen size', gerando: 'Building the figure…', erro: 'Could not build the figure.', legenda: 'Legend', sem: 'No legend items switched on.', credito: 'Taió Plumbing System · ' }
  };
  function idioma() { try { return (/[?&]lang=en/.test(location.search) || localStorage.getItem('tps_lang') === 'en') ? 'en' : 'pt'; } catch (e) { return 'pt'; } }
  function t(k) { return TXT[idioma()][k]; }

  // ---- cena principal: o maior grafico Plotly visivel, se ocupar pelo menos 35% da janela
  function alvo() {
    var melhor = null, area = 0;
    document.querySelectorAll('.js-plotly-plot').forEach(function (g) {
      var r = g.getBoundingClientRect(); if (r.width < 200 || r.height < 150) return;
      var cs = getComputedStyle(g); if (cs.display === 'none' || cs.visibility === 'hidden') return;
      var a = r.width * r.height; if (a > area) { area = a; melhor = g; }
    });
    if (melhor && area >= 0.35 * innerWidth * innerHeight) return melhor;
    // telas sem Plotly (three.js, globo 2D do GeoWorld): a maior <canvas> visivel que ocupe pelo menos 35% da janela
    var cv = null, a2 = 0;
    document.querySelectorAll('canvas').forEach(function (c) {
      if (c.closest('.js-plotly-plot')) return;
      var r = c.getBoundingClientRect(); if (r.width < 200 || r.height < 150) return;
      var cs = getComputedStyle(c); if (cs.display === 'none' || cs.visibility === 'hidden') return;
      var a = r.width * r.height; if (a > a2) { a2 = a; cv = c; }
    });
    return cv && a2 >= 0.35 * innerWidth * innerHeight ? cv : null;
  }
  function ehCanvas(g) { return !!g && g.tagName === 'CANVAS'; }

  // ---- legenda em HTML (telas three.js): a caixa #legenda como esta na tela, redesenhada como imagem (SVG com o HTML dentro)
  function visivel(e, hmin) {
    if (!e || e.hidden) return false;
    var r = e.getBoundingClientRect(), cs = getComputedStyle(e);
    return cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 40 && r.height > (hmin || 20);
  }
  function notasDom() {         // notas e linha de informacao que estao na tela (ex.: aviso do Tilt regional): entram na figura
    return Array.prototype.filter.call(document.querySelectorAll('[id^="nota"], #info'), function (e) { return visivel(e, 8) && !e.closest('#legenda'); });
  }
  function legendaDom() {       // lista de elementos que entram na coluna da legenda, ou null
    var e = document.getElementById('legenda');
    if (visivel(e)) return [e];
    var p = document.getElementById('painel');      // cubos de drone: avisos, legenda e fontes ficam no painel lateral
    if (p && visivel(p.querySelector('.leg'))) return Array.prototype.filter.call(p.querySelectorAll('.aviso, .leg, .nota'), visivel);
    return null;
  }
  var FLUIDO = false;      // true: nao copia largura/altura calculadas dos blocos, para a caixa poder ser refeita noutra largura
  function clonarComEstilo(o) {
    if (o.nodeType === 3) return o.cloneNode(false);
    if (o.nodeType !== 1) return null;
    var cs = getComputedStyle(o); if (cs.display === 'none') return null;
    var c = o.cloneNode(false), st = '';
    var bloco = FLUIDO && /^(block|flex|grid|list-item|table)/.test(cs.display) && o.tagName !== 'IMG';
    for (var i = 0; i < cs.length; i++) {
      if (bloco && /^(width|height|inline-size|block-size|min-width|min-height|max-width|max-height|perspective-origin|transform-origin)$/.test(cs[i])) continue;
      st += cs[i] + ':' + cs.getPropertyValue(cs[i]) + ';';
    }
    c.setAttribute('style', st); c.removeAttribute('class'); c.removeAttribute('id'); c.removeAttribute('hidden');
    if (o.tagName === 'IMG') {
      try { var k = document.createElement('canvas'); k.width = o.naturalWidth; k.height = o.naturalHeight; k.getContext('2d').drawImage(o, 0, 0); c.setAttribute('src', k.toDataURL('image/png')); } catch (e) { }
    }
    Array.prototype.forEach.call(o.childNodes, function (f) { var k2 = clonarComEstilo(f); if (k2) c.appendChild(k2); });
    return c;
  }
  async function legendaComoImagem(els, esc, wFix) {
    var W = wFix || Math.ceil(Math.max.apply(null, els.map(function (e) { return e.getBoundingClientRect().width; }))), H = 0, GAP = 8;
    FLUIDO = !!wFix;
    var caixa = document.createElement('div'); caixa.setAttribute('style', 'width:' + W + 'px;');
    els.forEach(function (el, k) {
      var c = clonarComEstilo(el);
      c.style.cssText += ';position:static;left:auto;right:auto;top:auto;bottom:auto;margin:0 0 ' + (k < els.length - 1 ? GAP : 0) + 'px 0;width:' + W + 'px;height:auto;max-height:none;overflow:visible;box-sizing:border-box;';
      caixa.appendChild(c);
    });
    FLUIDO = false;
    caixa.style.cssText = 'position:absolute;left:-99999px;top:0;visibility:hidden;width:' + W + 'px;';     // mede a altura do clone, ja na largura final
    document.body.appendChild(caixa); H = Math.ceil(caixa.getBoundingClientRect().height); caixa.remove();
    caixa.setAttribute('style', 'width:' + W + 'px;');
    var xml = new XMLSerializer().serializeToString(caixa);
    var svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + Math.round(W * esc) + '" height="' + Math.round(H * esc) + '" viewBox="0 0 ' + W + ' ' + H + '"><foreignObject x="0" y="0" width="' + W + '" height="' + H + '">' + xml + '</foreignObject></svg>';
    var img = await carregar('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg));
    return { img: img, w: W, h: H };
  }
  async function gerarCanvasComLegenda(gd, o) {
    var leg = legendaDom(); if (!leg) return o;
    var u = 1, li = await legendaComoImagem(leg, u);
    var fundo = getComputedStyle(document.body).backgroundColor || '#071729', claro = luminancia(fundo) > 0.55;
    var tinta = claro ? '#1A2230' : '#EEF2F7', suave = claro ? '#5B6678' : '#9AA6B8', regua = claro ? '#C9D0DB' : '#3A4558';
    var M = 18 * u, LARG = li.w + 2 * M, util = li.w;
    var medida = document.createElement('canvas').getContext('2d');
    var titulo = (document.title || '').replace(/\s+/g, ' ').trim();
    medida.font = '700 ' + 15 * u + 'px system-ui, Segoe UI, Arial, sans-serif';
    var linhasTit = quebrar(medida, titulo, util);
    var altCorpo = M + linhasTit.length * 19 * u + 38 * u + li.h, altRodape = 62 * u;
    var cv = document.createElement('canvas'); cv.width = o.width + Math.round(LARG); cv.height = Math.max(o.height, Math.ceil(altCorpo + altRodape));
    var ctx = cv.getContext('2d'); ctx.fillStyle = fundo; ctx.fillRect(0, 0, cv.width, cv.height);
    ctx.drawImage(o, 0, 0);
    var x0 = o.width + M, y = M + 14 * u;
    ctx.strokeStyle = regua; ctx.lineWidth = Math.max(1, u); ctx.beginPath(); ctx.moveTo(o.width, 0); ctx.lineTo(o.width, cv.height); ctx.stroke();
    ctx.font = '700 ' + 15 * u + 'px system-ui, Segoe UI, Arial, sans-serif'; ctx.fillStyle = tinta;
    linhasTit.forEach(function (l) { ctx.fillText(l, x0, y); y += 19 * u; });
    y += 4 * u; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x0 + util, y); ctx.stroke(); y += 14 * u;
    ctx.drawImage(li.img, x0, y, li.w, li.h);
    var yr = cv.height - M - 30 * u;
    ctx.beginPath(); ctx.moveTo(x0, yr - 12 * u); ctx.lineTo(x0 + util, yr - 12 * u); ctx.stroke();
    ctx.font = '400 ' + 11 * u + 'px system-ui, Segoe UI, Arial, sans-serif'; ctx.fillStyle = suave;
    ctx.fillText(t('credito') + AUTOR, x0, yr + 4 * u);
    ctx.fillText(new Date().toLocaleDateString(idioma() === 'en' ? 'en-GB' : 'pt-BR', { day: '2-digit', month: 'long', year: 'numeric' }), x0, yr + 20 * u);
    return cv;
  }

  // ---- legenda, como esta na tela agora: [{nome, cor, forma: area|linha|ponto}]
  function corValida(c) { return c && c !== 'none' && c !== 'transparent' && c !== 'rgba(0, 0, 0, 0)' ? c : null; }
  function lerLegenda(gd) {
    var itens = [], caixa = document.getElementById('ux-legenda');
    if (caixa) {
      caixa.querySelectorAll('.item').forEach(function (b) {
        if (b.getAttribute('aria-pressed') === 'false') return;
        var sw = b.querySelector('.sw'), nm = b.querySelector('span');
        if (!sw || !nm) return;
        var forma = /\blinha\b/.test(sw.className) ? 'linha' : /\bponto\b/.test(sw.className) ? 'ponto' : 'area';
        itens.push({ nome: nm.textContent.trim(), cor: getComputedStyle(sw).backgroundColor, forma: forma });
      });
      return itens;
    }
    gd.querySelectorAll('.legend g.traces').forEach(function (g) {
      if (parseFloat(getComputedStyle(g).opacity) < 0.9) return;                // desligado pelo clique na legenda do Plotly
      var tx = g.querySelector('.legendtext'); if (!tx) return;
      var cor = null, forma = 'area', el;
      if ((el = g.querySelector('.legendfill path')) && corValida(getComputedStyle(el).fill)) { cor = getComputedStyle(el).fill; }
      if (!cor && (el = g.querySelector('.legendlines path')) && corValida(getComputedStyle(el).stroke)) { cor = getComputedStyle(el).stroke; forma = 'linha'; }
      if (!cor && (el = g.querySelector('.legendpoints path, .legendsymbols path'))) {
        var cs = getComputedStyle(el); cor = corValida(cs.fill) || corValida(cs.stroke); forma = 'ponto';
      }
      var tr = g.__data__ && g.__data__[0] && g.__data__[0].trace;                  // o tipo da curva decide o simbolo
      if (tr) {
        if (/^(mesh3d|surface|isosurface|volume)$/.test(tr.type) || tr.fill && tr.fill !== 'none') forma = 'area';
        else if (/lines/.test(tr.mode || '') && !/markers/.test(tr.mode || '')) forma = 'linha';
        else if (/markers/.test(tr.mode || '') || tr.type === 'scatter3d') forma = 'ponto';
      }
      if (cor) itens.push({ nome: tx.textContent.trim(), cor: cor, forma: forma });
    });
    return itens;
  }

  // ---- composicao em canvas
  function luminancia(css) {
    var m = String(css).match(/\d+(\.\d+)?/g); if (!m || m.length < 3) return 0;
    return (0.2126 * m[0] + 0.7152 * m[1] + 0.0722 * m[2]) / 255;
  }
  function fundoDe(gd) {
    var c = gd.layout && gd.layout.paper_bgcolor;
    var tmp = document.createElement('i'); tmp.style.color = c || ''; document.body.appendChild(tmp);
    var cor = c ? getComputedStyle(tmp).color : null; tmp.remove();
    if (cor && !/rgba\(.*,\s*0\)$/.test(cor)) return cor;
    var b = getComputedStyle(document.body).backgroundColor;
    return /rgba\(.*,\s*0\)$/.test(b) ? 'rgb(255,255,255)' : b;
  }
  function quebrar(ctx, texto, larg) {
    var linhas = [], atual = '';
    texto.split(/\s+/).forEach(function (p) {
      var junto = atual ? atual + ' ' + p : p;
      if (ctx.measureText(junto).width > larg && atual) { linhas.push(atual); atual = p; } else atual = junto;
    });
    if (atual) linhas.push(atual);
    return linhas.length ? linhas : [''];
  }
  function simbolo(ctx, it, x, y, u, contorno) {  // y = linha de base do texto; o contorno fino garante que cores quase iguais ao fundo (preto no escuro) apareçam
    ctx.fillStyle = it.cor; ctx.strokeStyle = contorno; ctx.lineWidth = Math.max(1, 0.8 * u);
    if (it.forma === 'linha') { ctx.fillRect(x, y - 7 * u, 18 * u, 3.4 * u); ctx.strokeRect(x, y - 7 * u, 18 * u, 3.4 * u); }
    else if (it.forma === 'ponto') { ctx.beginPath(); ctx.arc(x + 9 * u, y - 5.5 * u, 4.6 * u, 0, 6.2832); ctx.fill(); ctx.stroke(); }
    else { ctx.fillRect(x, y - 12 * u, 14 * u, 14 * u); ctx.strokeRect(x, y - 12 * u, 14 * u, 14 * u); }
  }
  function carregar(url) { return new Promise(function (ok, no) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = no; i.src = url; }); }

  async function gerar(esc, comLegenda) {
    var gd = alvo(); if (!gd) throw new Error('sem cena');
    if (ehCanvas(gd)) {      // three.js / 2D: o quadro como esta na tela (o contexto WebGL guarda o ultimo desenho), sobre o fundo da pagina
      var o = document.createElement('canvas'); o.width = gd.width; o.height = gd.height;
      var cx = o.getContext('2d'); cx.fillStyle = getComputedStyle(document.body).backgroundColor || '#071729'; cx.fillRect(0, 0, o.width, o.height);
      cx.drawImage(gd, 0, 0); return comLegenda ? gerarCanvasComLegenda(gd, o) : o;
    }
    var w = gd.clientWidth, h = gd.clientHeight;
    esc = Math.min(esc, 9000 / Math.max(w, h));
    var itens = comLegenda ? lerLegenda(gd) : [];
    var fundo = fundoDe(gd), claro = luminancia(fundo) > 0.55;
    var tinta = claro ? '#1A2230' : '#EEF2F7', suave = claro ? '#5B6678' : '#9AA6B8', regua = claro ? '#C9D0DB' : '#3A4558', acento = claro ? '#0B7BA3' : '#13BBE6';
    var tinhaLegenda = !!(gd._fullLayout && gd._fullLayout.showlegend);      // legenda do Plotly (mesmo a que e padrao): sai da imagem, a coluna ao lado a substitui
    if (tinhaLegenda && comLegenda) await Plotly.relayout(gd, { showlegend: false });
    var url;
    try { url = await Plotly.toImage(gd, { format: 'png', width: w, height: h, scale: esc }); }
    finally { if (tinhaLegenda && comLegenda) await Plotly.relayout(gd, { showlegend: true }); }
    var img = await carregar(url);
    if (!comLegenda) { return fundirSemLegenda(img); }
    var u = esc, LARG = 290 * u, M = 18 * u, util = LARG - 2 * M;
    var medida = document.createElement('canvas').getContext('2d');
    var titulo = (document.title || '').replace(/\s+/g, ' ').trim();
    medida.font = '700 ' + 15 * u + 'px system-ui, Segoe UI, Arial, sans-serif';
    var linhasTit = quebrar(medida, titulo, util);
    medida.font = '400 ' + 13 * u + 'px system-ui, Segoe UI, Arial, sans-serif';
    var blocos = itens.map(function (it) { return quebrar(medida, it.nome, util - 24 * u); });
    var niNotas = null, notas = notasDom();
    if (notas.length) { try { niNotas = await legendaComoImagem(notas, u, Math.round(util / u)); } catch (e) { niNotas = null; } }
    var altCorpo = M + linhasTit.length * 19 * u + 14 * u + 40 * u + (niNotas ? niNotas.h * u + 20 * u : 0) + (itens.length ? blocos.reduce(function (s, l) { return s + l.length * 17 * u + 7 * u; }, 0) : 20 * u);
    var altRodape = 62 * u;
    var altura = Math.max(img.height, Math.ceil(altCorpo + altRodape));
    var cv = document.createElement('canvas'); cv.width = img.width + Math.round(LARG); cv.height = altura;
    var ctx = cv.getContext('2d');
    ctx.fillStyle = fundo; ctx.fillRect(0, 0, cv.width, cv.height);
    ctx.drawImage(img, 0, 0);
    var x0 = img.width + M, y = M + 14 * u;
    ctx.strokeStyle = regua; ctx.lineWidth = Math.max(1, u); ctx.beginPath(); ctx.moveTo(img.width, 0); ctx.lineTo(img.width, cv.height); ctx.stroke();
    ctx.textBaseline = 'alphabetic';
    ctx.font = '700 ' + 15 * u + 'px system-ui, Segoe UI, Arial, sans-serif'; ctx.fillStyle = tinta;
    linhasTit.forEach(function (l) { ctx.fillText(l, x0, y); y += 19 * u; });
    y += 4 * u; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x0 + util, y); ctx.stroke(); y += 18 * u;
    ctx.font = '700 ' + 11 * u + 'px system-ui, Segoe UI, Arial, sans-serif'; ctx.fillStyle = acento;
    ctx.fillText(t('legenda').toUpperCase(), x0, y); y += 8 * u;
    ctx.font = '400 ' + 13 * u + 'px system-ui, Segoe UI, Arial, sans-serif';
    if (!itens.length) { ctx.fillStyle = suave; y += 14 * u; ctx.fillText(t('sem'), x0, y); }
    itens.forEach(function (it, k) {
      y += 17 * u; simbolo(ctx, it, x0, y, u, regua);
      ctx.fillStyle = tinta; blocos[k].forEach(function (l, j) { if (j) y += 17 * u; ctx.fillText(l, x0 + 24 * u, y); });
      y += 7 * u;
    });
    if (niNotas) { y += 6 * u; ctx.strokeStyle = regua; ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x0 + util, y); ctx.stroke(); y += 12 * u; ctx.drawImage(niNotas.img, x0, y, niNotas.w * u, niNotas.h * u); y += niNotas.h * u; }
    var yr = cv.height - M - 30 * u;
    ctx.strokeStyle = regua; ctx.beginPath(); ctx.moveTo(x0, yr - 12 * u); ctx.lineTo(x0 + util, yr - 12 * u); ctx.stroke();
    ctx.font = '400 ' + 11 * u + 'px system-ui, Segoe UI, Arial, sans-serif'; ctx.fillStyle = suave;
    ctx.fillText(t('credito') + AUTOR, x0, yr + 4 * u);
    ctx.fillText(new Date().toLocaleDateString(idioma() === 'en' ? 'en-GB' : 'pt-BR', { day: '2-digit', month: 'long', year: 'numeric' }), x0, yr + 20 * u);
    return cv;
  }
  function fundirSemLegenda(img) { var cv = document.createElement('canvas'); cv.width = img.width; cv.height = img.height; cv.getContext('2d').drawImage(img, 0, 0); return cv; }

  function nomeArquivo(sufixo) {
    var base = (document.title || 'taio').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^A-Za-z0-9]+/g, '_').replace(/^_|_$/g, '').toLowerCase();
    return base + '_' + new Date().toISOString().slice(0, 10) + sufixo + '.png';
  }
  function baixar(cv, nome) {
    cv.toBlob(function (b) {
      var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = nome; document.body.appendChild(a); a.click();
      setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1500);
    }, 'image/png');
  }

  // ---- interface: botao na caixa de botoes do topo + menu
  var st = document.createElement('style');
  st.textContent = '#tps-exp-menu{position:fixed;z-index:2147483100;min-width:250px;background:rgba(7,23,41,.97);color:#F1F5F9;border:1px solid ' + CFG.acc + ';border-radius:8px;padding:4px;font:400 12px/1.3 Inter,Montserrat,Arial,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.45)}' +
    '#tps-exp-menu .t{padding:6px 10px 4px;font-weight:700;font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:' + CFG.acc + '}' +
    '#tps-exp-menu button{display:block;width:100%;text-align:left;background:transparent;color:inherit;border:0;border-radius:5px;padding:7px 10px;font:inherit;cursor:pointer;min-height:34px}' +
    '#tps-exp-menu button:hover,#tps-exp-menu button:focus-visible{background:rgba(19,187,230,.18);outline:none}' +
    '#tps-exp-menu button small{display:block;opacity:.65;font-size:11px}' +
    '@media (max-width:1250px){#tps-exp-btn .rot{display:none}}' +
    '#tps-exp-aviso{position:fixed;z-index:2147483200;left:50%;bottom:22px;transform:translateX(-50%);background:rgba(7,23,41,.96);color:#F1F5F9;border:1px solid ' + CFG.acc + ';border-radius:8px;padding:9px 16px;font:600 12px Inter,Arial,sans-serif}';
  document.head.appendChild(st);

  var botao = null, menu = null, aviso = null;
  function fecharMenu() { if (menu) { menu.remove(); menu = null; document.removeEventListener('keydown', tecla); document.removeEventListener('mousedown', fora, true); } }
  function tecla(e) { if (e.key === 'Escape') { fecharMenu(); botao && botao.focus(); } }
  function fora(e) { if (menu && !menu.contains(e.target) && e.target !== botao) fecharMenu(); }
  function mostrarAviso(txt) {
    if (!aviso) { aviso = document.createElement('div'); aviso.id = 'tps-exp-aviso'; aviso.className = 'noi18n'; aviso.setAttribute('role', 'status'); document.body.appendChild(aviso); }
    aviso.textContent = txt; aviso.style.display = txt ? '' : 'none';
  }
  async function executar(esc, comLegenda, sufixo) {
    fecharMenu(); mostrarAviso(t('gerando'));
    try { var cv = await gerar(esc, comLegenda); baixar(cv, nomeArquivo(sufixo)); mostrarAviso(''); }
    catch (e) { console.error('[tps-export]', e); mostrarAviso(t('erro')); setTimeout(function () { mostrarAviso(''); }, 3500); }
  }
  function abrirMenu() {
    if (menu) { fecharMenu(); return; }
    menu = document.createElement('div'); menu.id = 'tps-exp-menu'; menu.className = 'noi18n'; menu.setAttribute('role', 'menu');
    var tt = document.createElement('div'); tt.className = 't'; tt.textContent = t('menu'); menu.appendChild(tt);
    var itensMenu = ehCanvas(alvo()) ? (legendaDom() ? [['f1', 'f1d', 1, true, '']] : []).concat([['so', 'sodc', 1, false, '_cena']])
      : [['f2', 'f2d', 2, true, ''], ['f4', 'f4d', 4, true, '_4x'], ['so', 'sod', 2, false, '_cena']];
    itensMenu.forEach(function (o) {
      var b = document.createElement('button'); b.type = 'button'; b.setAttribute('role', 'menuitem');
      b.appendChild(document.createTextNode(t(o[0]))); var s = document.createElement('small'); s.textContent = t(o[1]); b.appendChild(s);
      b.onclick = function () { executar(o[2], o[3], o[4]); }; menu.appendChild(b);
    });
    document.body.appendChild(menu);
    var r = botao.getBoundingClientRect(); menu.style.top = Math.round(r.bottom + 6) + 'px';
    menu.style.left = Math.max(8, Math.min(innerWidth - menu.offsetWidth - 8, r.right - menu.offsetWidth)) + 'px';
    document.addEventListener('keydown', tecla); document.addEventListener('mousedown', fora, true);
    var p = menu.querySelector('button'); if (p) p.focus();
  }
  function rotular() { if (botao) { botao.textContent = ''; botao.appendChild(document.createTextNode('⤓')); var s = document.createElement('span'); s.className = 'rot'; s.textContent = ' ' + t('botao'); botao.appendChild(s); botao.title = t('menu'); botao.setAttribute('aria-label', t('menu')); } }
  function montarBotao() {
    var caixa = document.getElementById('tps-i18n-box');
    if (!caixa || !alvo()) return false;
    if (!botao) {
      botao = document.createElement('button'); botao.type = 'button'; botao.id = 'tps-exp-btn'; botao.setAttribute('aria-haspopup', 'menu');
      botao.onclick = abrirMenu;
      var info = Array.prototype.find.call(caixa.children, function (b) { return b.textContent === 'ⓘ'; });
      caixa.insertBefore(botao, info || null);
    }
    rotular(); return true;
  }
  window.addEventListener('tps-lang', function () { rotular(); if (menu) { fecharMenu(); } });
  var tentativas = 0;
  (function procurar() { if (montarBotao() || ++tentativas > 40) return; setTimeout(procurar, 750); })();
  window.TPSExport = { gerar: gerar, lerLegenda: function () { var g = alvo(); return g ? lerLegenda(g) : []; } };
})();
"""


def _bloco(acc):
    js = JS.replace("__CFG__", json.dumps(dict(acc=acc), ensure_ascii=False))
    return f"{INI}<script>{js}</script>{FIM}"


def injetar(caminho, acc="#13BBE6"):
    """Injeta (ou substitui) o bloco de exportacao antes de </body>."""
    p = Path(caminho)
    t = p.read_text(encoding="utf-8")
    t = re.sub(re.escape(INI) + r".*?" + re.escape(FIM), "", t, flags=re.S)
    t = re.sub(re.escape(INI_H) + r".*?" + re.escape(FIM_H), "", t, flags=re.S)
    plotly = any(m in t for m in ("Plotly.newPlot", "Plotly.react", "plotly-graph-div"))
    canvas = (not plotly) and ("WebGLRenderer" in t or '<canvas id="mapa"' in t)
    if not (plotly or canvas):   # hub, mapa Leaflet: nada a exportar por aqui
        p.write_text(t, encoding="utf-8")
        return p
    if canvas and "WebGLRenderer" in t and not re.search(r"preserveDrawingBuffer\s*:\s*true", t):
        # three.js apaga o quadro depois de mostrar; sem isto o PNG sairia em branco. Roda antes de qualquer outro script.
        h = t.find("<head>")
        if h >= 0:
            h += len("<head>"); t = t[:h] + INI_H + "<script>" + HEAD_JS + "</script>" + FIM_H + t[h:]
    k = t.rfind("</body>")
    bloco = _bloco(acc)
    t = (t[:k] + bloco + t[k:]) if k >= 0 else t + bloco
    p.write_text(t, encoding="utf-8")
    return p
