# Zoom 3D — Taió

**Versão 1.0** · Projeto *Taió Plumbing System* (Mestrado em Geologia, UFSC)

🔗 **Acesso:** <https://thubaraleii.github.io/ZOOM3D/zooms_3d_taio.html>

Cinco modelos 3D de detalhe (Plotly, HTML autônomo) do sistema intrusivo de Taió, cada um como **bloco sólido** com relevo,
empilhamento sedimentar, soleiras e diques em volume, e ferramenta de corte.


## Recortes

| Aba | Recorte |
|---|---|
| A | Bela Vista |
| B | Pechincha |
| C | Domínio norte |
| D | Domínio sul |
| E | Horst (esquemático) |

Os retângulos (UTM 22S, SIRGAS 2000) estão no dicionário `ZOOMS` de `gerar_zooms_3d.py`.

## Funcionalidades

- **Textura:** geologia (polígonos exatos colados no relevo), satélite ou hipsometria.
- **Corte** em X (Leste–Oeste) ou Y (Norte–Sul), com controle deslizante e **Inverter lado**. O corte recorta a malha por um plano e calcula a **face do corte** no navegador (empilhamento, soleira e dique); a caixa e a escala permanecem fixas.
- **Camadas:** pontos de campo, geoquímica (Alto/Baixo-Ti), poços, e estruturas — falha CPRM, fratura CPRM, falha de campo (traço de rumo) e lineamentos positivo/negativo, cada um com seu botão.
- **Exagero vertical** de 1× a 8× (padrão 3×).
- **Outros modelos** (botões na barra): Plumbing System 3D e Modelo Evolutivo.

## Aba E — Horst (modelo esquemático)

Bloco de todo o domínio de Taió (≈ 23 × 35 km) com o **horst** definido em `horst.shp` (linha “Alto”: três falhas que o limitam; linhas “baixo”: extremidades) e **grabens subordinados** nos dois flancos.

- **Zonas rígidas:** horst, grabens (faixa de 3 km a cada lado do horst) e restante do bloco; relevo, decalques geológicos, soleiras, diques, paredes e camadas vetoriais são recortados por zona, de modo que as falhas são degraus verticais exatos.
- **Basculamento:** o rejeito do horst varia linearmente de ~8 % do máximo na borda norte (linha “baixo”) a 100 % na quina sul; os grabens afundam até 35 % do rejeito do horst, com suavização perto da extremidade sul.
- **Controles:** controle deslizante de **rejeito** (0–300 m) e botão **Subir / descer** (única animação); camadas **Planos de falha** (fitas verticais do topo à base), **Traços** (falhas do horst, limites “baixo” e falhas subordinadas) e **Rótulos**.
- **Paredes de falha:** nas bordas do horst (e nas falhas dos grabens) o bloco mais alto exibe a coluna completa — cada unidade e a base — de modo que o degrau exposto mostra as camadas.
- **Corte** X/Y com face de corte que acompanha os degraus nas falhas; laje cinza “Base (não modelada)” de 300 m abaixo do pacote sedimentar, só para que as falhas desçam além do modelo estratigráfico.
- **Parâmetros** (`gerar_zooms_3d.py`): `LARGURA_GRABEN`, `T_MAX_HORST`, `A_HORST`, `G_GRABEN`, `EXTRA_BASE`.
- O rejeito é **ilustrativo**: com rejeito 0 o bloco é o modelo calibrado nos dados; valores maiores são uma representação esquemática, não uma medida.

## Dados e métodos

- Malha de relevo de ~200 vértices no eixo maior, a partir do MDE de drone; geologia triangulada com os nós da malha, sem sobreposição.
- Soleira e dique apagam o sedimentar: as camadas acima da base do corpo não existem dentro do polígono, de modo que não há superfícies sobrepostas.
- Chão do bloco na base do empilhamento (854 m de profundidade cumulativa no modelo).

## Idioma e navegação

- **Idioma:** o botão **EN / PT**, ao lado do logotipo, alterna a interface entre português e inglês em tempo real (menus, legendas, dicas, popups, rótulos e textos 3D). O padrão é **sempre o português**; o inglês vale na página aberta com `?lang=en`, parâmetro que o botão e os links entre as páginas repassam.
- **Hub:** o botão **← Hub** volta à página inicial do projeto, mantendo o idioma.
- **Tradução:** feita no navegador por dicionário (`tps_i18n_dict.py`, embutido na página por `tps_i18n.py` ao gerar o HTML). Dados de origem em português (por exemplo, descrições de campo e nomes próprios de unidades) permanecem no idioma original.

## Uso

Abra `zooms_3d_taio.html` no navegador ou acesse as versões publicadas. Arraste para orbitar e role para ampliar.

## Regenerar os produtos

O repositório contém o HTML publicado e o script gerador. Para regenerar é necessário o conjunto de dados do projeto
(modelo digital de elevação, litologia, pontos de campo, lineamentos, poços), que **não é distribuído** neste repositório.

```bash
python gerar_zooms_3d.py
# a aba E também lê 2_Banco_de_Dados/dados_base/horst.shp
```

Dependências Python: `geopandas`, `numpy`, `pandas`, `plotly`, `pyproj`, `rasterio`, `scipy`, `shapely`, `contextily`, `openpyxl`.

Requer a biblioteca `gerar_visualizador_3d.py` (Modelo 3D) e o modelo de camadas (`modelo_camadas.py`).

## Estrutura

```
zooms_3d_taio.html           4 recortes e o Horst
gerar_zooms_3d.py            gerador dos recortes
assets/                      logotipo e ícones
```

## Referências

1. Müller, C. (2018). *Caracterização petrográfica e geoquímica de rochas intrusivas do Grupo Serra Geral no município de Taió, Santa Catarina, Brasil*. Trabalho de Conclusão de Curso (Geologia), Universidade Federal de Santa Catarina, Florianópolis. Orientador: B. L. Waichel; coorientador: L. Del Mouro.
2. Milani, E. J.; Melo, J. H. G.; Souza, P. A.; Fernandes, L. A.; França, A. B. (2007). Bacia do Paraná. *Boletim de Geociências da Petrobras*, 15(2), 265–287.
3. Schneider, R. L.; Mühlmann, H.; Tommasi, E.; Medeiros, R. A.; Daemon, R. F.; Nogueira, A. A. (1974). Revisão estratigráfica da Bacia do Paraná. In: *Anais do 28º Congresso Brasileiro de Geologia*, Porto Alegre, SBG, 1, 41–65.
4. Frank, H. T.; Gomes, M. E. B.; Formoso, M. L. L. (2009). Review of the areal extent and the volume of the Serra Geral Formation, Paraná Basin, South America. *Pesquisas em Geociências*, 36(1), 49–57.
5. Peate, D. W. (1997). The Paraná–Etendeka Province. In: Mahoney, J. J.; Coffin, M. F. (eds.), *Large Igneous Provinces*. AGU Geophysical Monograph 100, 217–245.
6. Plotly Technologies Inc. (2015). **Collaborative data science** (Plotly.js). Montréal. <https://plot.ly>
7. Mapzen / Amazon Web Services. **Terrain Tiles** (formato Terrarium). <https://registry.opendata.aws/terrain-tiles/>
8. CPRM/SGB — Serviço Geológico do Brasil. **Geologia e Recursos Minerais do Estado de Santa Catarina — Mapa Geológico 1:500.000 (SIG SC)**. <https://geosgb.sgb.gov.br>
9. ANP — Agência Nacional do Petróleo, Gás Natural e Biocombustíveis. **Dados abertos — poços**. <https://www.gov.br/anp>
10. Harris, C. R. et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362.
11. Virtanen, P. et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.
12. Jordahl, K. et al. **GeoPandas**. Zenodo. <https://geopandas.org>; Gillies, S. et al. **Shapely** e **Rasterio**. <https://github.com/shapely/shapely>, <https://github.com/rasterio/rasterio>.

## Licença e uso

- **Código** (scripts de geração e JavaScript das páginas): licença **MIT** — ver [`LICENSE`](LICENSE).
- **Produtos gerados** (HTML, figuras, tabelas derivadas): **CC BY 4.0** — uso, adaptação e redistribuição permitidos com atribuição ao autor.
- **Dados de terceiros** incorporados mantêm as licenças e os termos das fontes originais (tabela em *Créditos e fontes de dados*).
- Os modelos são **interpretativos** e dependem da qualidade e da densidade dos dados de entrada; **não substituem** estudo geológico, hidrogeológico ou geotécnico de detalhe, nem devem ser usados como base única para decisões de engenharia, perfuração ou licenciamento.
- Fornecido “como está”, sem garantias de qualquer tipo.

Bibliotecas e ferramentas de terceiros, com suas licenças: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## Créditos e fontes de dados

| Fonte | Uso | Termos |
|---|---|---|
| Levantamento de campo do autor | Pontos, estruturas, lineamentos e MDE de drone | CC BY 4.0 (autor) |
| Geoquímica de rocha total — LABLAM/UFSC, com participação do autor e de Caroline Müller | Amostras e classificação Alto/Baixo-Ti; 17 amostras publicadas em Müller (2018), analisadas no Acme Analytical Laboratories (Vancouver) | Citar Müller (2018) junto com este projeto |
| CPRM/SGB — Mapa Geológico de Santa Catarina 1:500.000 (SIG SC) | Geologia, falhas, fraturas e diques | Dados abertos CPRM/SGB — citar a fonte |
| ANP — tabela de poços (dados abertos) | Posição e profundidade total dos poços | Dados abertos ANP — citar a fonte |
| CPRM (2013) — Mapa Hidrogeológico de Santa Catarina | Poços do Sistema Aquífero Guarani | Citar a fonte |
| Compilação de poços ANP/CPRM do projeto PMP | Topos de unidade e intervalos intrusivos | Citar a ANP e a CPRM |
| AWS Terrain Tiles (Terrarium) | Relevo e batimetria regionais | SRTM e GMTED2010: cortesia do U.S. Geological Survey. ETOPO1: NOAA (não usar para navegação) |
| Esri World Imagery | Imagem de satélite | Termos da Esri. Tiles © Esri — Source: Esri, i-cubed, USDA, USGS, AEX, GeoEye, Getmapping, Aerogrid, IGN, IGP, UPR-EGP, and the GIS User Community |

## Agradecimentos

A **Caroline Müller**, pelos dados de laboratório do LABLAM/UFSC, produzidos com a participação dela e do autor. Segundo Müller (2018), as saídas de campo, as análises químicas e as lâminas daquele trabalho tiveram apoio financeiro da Repsol.

## Como citar

> JESUS, A. H. de. **Zoom 3D — Taió**, versão 1.0. 2026. Projeto *Taió Plumbing System* — Mestrado em Geologia, UFSC. Disponível em: <https://thubaraleii.github.io/ZOOM3D/zooms_3d_taio.html>.

## Autoria

**Afonso Henrique de Jesus** — Mestrado em Geologia, Universidade Federal de Santa Catarina (UFSC).
Projeto: *Architecture and Geochemical Evolution of the Taió Intrusive Plumbing System* (Taió, SC — Bacia do Paraná).

## Duas páginas e cubos de detalhe

- `zooms_3d_taio.html` (**Zoom 3D**) agora só tem os recortes de detalhe: Bela Vista, Pechincha e Domínio norte. A barra tem links para os **cubos geológicos sobre o relevo do drone** (Bela Vista e Setor Norte, pasta `cubos/`). A geometria em profundidade dos cubos não é medida.
- `horst_3d_taio.html` traz só o **Horst** (escala maior, modelo esquemático), com link de ida e volta; o **Domínio sul** (D) fica no Zoom 3D com A, B e C.
- Os dois são gerados por `gerar_zooms_3d.py` (dicionário `PAGINAS`).

## Cubinhos de geofísica (Central, Norte e Sul)

`gerar_cubos_geofisica.py` lê os mapas de cor de `0_ORGANIZADO\02_Dados_GIS_Base\Geofisica_Organizada` (só leitura), reprojeta para UTM 22S e grava `cubos\geof_central.html`, `geof_norte.html` e `geof_sul.html` (three.js em `cubos\vendor\three`, sem rede). Cada cubo mostra a **magnetometria** e o **sinal analítico** sobre o relevo do modelo, com a barra de cores recebida junto de cada mapa.

Ressalvas (também escritas nas páginas): os arquivos são **imagens coloridas**, sem os valores numéricos; a escala de cada setor é própria; o volume abaixo do relevo é só forma (não há geofísica nem geologia em profundidade); o relevo do modelo é mais grosseiro que os mapas; origem e processamento dos mapas **a confirmar**. `Taio_Sul_Sinal_Mag_fromKMZ.tif` (sem barra de cores) não é usado. Central e Sul só aparecem no recorte do Horst; o Norte cai na Bela Vista (Zoom 3D) e no Horst.

**Projeção nas paredes.** Botão em "Camadas" (ligado por padrão): repete o mapa de superfície para baixo nas quatro paredes do bloco, escurecendo com a profundidade. Cada ponto da parede usa o pixel com dado mais próximo da borda do mapa; onde não há dado perto, a parede fica cinza. É **extrusão vertical**, não profundidade medida nem modelada: os arquivos recebidos são imagens da superfície. Profundidade de verdade exigiria os grids numéricos (ex.: deconvolução de Euler), ainda não recebidos.

**Tilt regional onde falta o mapa local.** Botão em "Camadas" (ligado por padrão): o recorte de `Regional_Tilt_AGG_mag_4012.tif` sobre a área de cada cubo entra por baixo do mapa local, no relevo e nas paredes, desenhado mais escuro. É outro mapa (aéreo, pixel de ~78 m, sem barra de cores e com outra escala): não compare as cores com as do mapa local. Nas três áreas o Tilt varia pouco, então aparece quase uniforme. O arquivo regional é Tilt, não sinal analítico.

## Corte (28/12/2026)
Trocar o corte (Sem corte / Leste–Oeste / Norte–Sul) agora redesenha só o corte, sem refazer visibilidade, cores e escala: Zoom 3D 1,7 s → ~0,45 s; Horst 3,4 s → ~1,4 s (medido com GPU de software).
