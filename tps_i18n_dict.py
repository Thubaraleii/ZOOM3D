"""Dicionario PT -> EN das interfaces do projeto Taio Plumbing System.
DICT: texto inteiro (apos trim). RX: regex (padrao, flags, substituicao com $1..). FRAG: substrings (aplicadas por ultimo)."""

DICT = {
    'Soleira Alto-Ti': 'High-Ti sill',
    'Soleira Baixo-Ti': 'Low-Ti sill',
    'Finger Alto-Ti': 'High-Ti finger',
    'Dique Alto-Ti': 'High-Ti dike',
    'Dique Baixo-Ti': 'Low-Ti dike',
    'Dique sem classe': 'Unclassified dike',
    'Área mapeada por classe:': 'Mapped area by class:',
    'Cota do fundo = relevo (Terrain Tiles) na boca − profundidade total. Unidades calibradas nos topos da planilha PMP/ANP (Irati, Palermo, Rio Bonito e base do Rio Bonito) para os poços do recorte que a planilha cobre; Teresina e Serra Alta não têm topo separado na fonte e seguem a tendência regional. Longe dos poços as superfícies são extrapoladas.': 'Bottom elevation = relief (Terrain Tiles) at the wellhead − total depth. Units calibrated to the tops in the PMP/ANP spreadsheet (Irati, Palermo, Rio Bonito and the base of Rio Bonito) for the cutout wells the spreadsheet covers; Teresina and Serra Alta have no separate top in the source and follow the regional trend. Far from the wells the surfaces are extrapolated.',
    # ---------------- comum ----------------
    "Criado por Afonso Henrique de Jesus": "Created by Afonso Henrique de Jesus",
    "Corte": "Cut", "Leste → Oeste": "East → West", "Oeste → Leste": "West → East", "Norte → Sul": "North → South", "Sul → Norte": "South → North",
    "Animar corte": "Animate cut", "Cor": "Color", "Hipsometria": "Hypsometry", "Geologia": "Geology", "Satélite": "Satellite",
    "Camadas": "Layers", "Topografia": "Topography", "Sólido": "Solid", "Campo": "Field", "Geoquímica": "Geochemistry",
    "Estruturas": "Structures", "Falha CPRM": "CPRM fault", "Fratura CPRM": "CPRM fracture", "Falha de campo": "Field fault",
    "Vista": "View", "Girar": "Rotate", "Exagero vertical": "Vertical exaggeration", "3× (padrão)": "3× (default)",
    "Tema": "Theme", "Escuro": "Dark", "Claro": "Light", "Mapa": "Map", "Textura": "Texture",
    "Depósito quaternário": "Quaternary deposit", "Soleira": "Sill", "Dique": "Dike", "Diques": "Dikes",
    "Elevação (m)": "Elevation (m)", "Poços": "Wells", "Poço": "Well", "Pontos de campo": "Field points",
    "Geoquímica (Alto/Baixo-Ti)": "Geochemistry (High/Low-Ti)", "Poços (ANP/SAG)": "Wells (ANP/SAG)",
    "Lineamento positivo": "Positive lineament", "Lineamento negativo": "Negative lineament",
    "Lineamento Positivo": "Positive lineament", "Lineamento Negativo": "Negative lineament",
    "Falha (CPRM)": "Fault (CPRM)", "Fratura (CPRM)": "Fracture (CPRM)", "Diques (CPRM)": "Dikes (CPRM)",
    "Área de estudo (Taió)": "Study area (Taió)", "Outras unidades": "Other units", "Sem dado": "No data",
    "Geologia SC (CPRM)": "SC geology (CPRM)", "Mapa geológico atualizado": "Updated geological map",
    "Satélite (Esri)": "Satellite (Esri)", "Relevo/Topográfico": "Relief/Topographic", "OSM Padrão": "OSM Standard",
    "Soleira (diabásio)": "Sill (diabase)", "Encaixante — Teresina": "Host rock — Teresina", "Encaixante — Serra Alta": "Host rock — Serra Alta",
    "Encaixante — Irati": "Host rock — Irati", "Encaixante — Palermo": "Host rock — Palermo", "Encaixante — Rio Bonito": "Host rock — Rio Bonito",
    "Encaixante — indefinida": "Host rock — undefined", "Outra/indefinida": "Other/undefined", "Outra estrutura": "Other structure",
    "Acamamento sedimentar": "Sedimentary bedding", "Fratura/falha": "Fracture/fault", "Dique provável (relevo +)": "Probable dike (positive relief)",
    "Dique confirmado": "Confirmed dike", "Falha/dique ambíguo (relevo −)": "Ambiguous fault/dike (negative relief)",
    "Contato sill/encaixante": "Sill/host-rock contact", "Fábrica interna da intrusão": "Intrusion internal fabric",
    "Lineamentos (satélite)": "Lineaments (satellite)", "Lineam. satélite": "Satellite lineam.",
    "Sim": "Yes", "Não": "No",
    # ---------------- hub ----------------
    "TAIÓ — Sistema Intrusivo · Plumbing System": "TAIÓ — Intrusive System · Plumbing System",
    "Modelagem do sistema intrusivo em profundidade": "Depth modelling of the intrusive system",
    "Modelagem 3D e seção transversal interativa do sistema intrusivo (sill/dique) de Taió — Mestrado em Geologia, UFSC.":
        "3D modelling and interactive cross-section of the Taió intrusive system (sill/dike) — MSc in Geology, UFSC.",
    "Mapa em tela cheia com zoom/pan contínuo (Leaflet): pontos de campo, mapa geológico atualizado, sill/dique, dados estruturais e camadas de referência (rios/estradas/localidades).":
        "Full-screen map with continuous zoom/pan (Leaflet): field points, updated geological map, sill/dike, structural data and reference layers (rivers/roads/localities).",
    "Painel com dados geoquímicos do sistema intrusivo de Taió, com visualizações para exploração dos elementos e relações geoquímicas.":
        "Dashboard with geochemical data of the Taió intrusive system, with visualizations to explore the elements and geochemical relationships.",
    "Seção 2D interativa": "Interactive 2D section",
    "Mapa em planta + seção transversal sincronizados, com linha de corte rotacionável, pontos de campo, dados estruturais e camadas de referência (rios/estradas/localidades).":
        "Plan-view map + synchronized cross-section, with a rotatable cut line, field points, structural data and reference layers (rivers/roads/localities).",
    "Modelo 3D interativo": "Interactive 3D model",
    "Cubão 3D com topografia real, corpos intrusivos, formações sedimentares e ferramenta de corte com 4 direções. Modos de cor: hipsometria, mapa geológico e satélite.":
        "3D block with real topography, intrusive bodies, sedimentary formations and a cutting tool with 4 directions. Color modes: hypsometry, geological map and satellite.",
    "Cinco blocos 3D de detalhe — Bela Vista, Pechincha, Domínio norte, Domínio sul e o Horst (basculamento esquemático com grabens subordinados) — com relevo real, empilhamento sedimentar, soleiras, diques, lineamentos, pontos de campo e poços.":
        "Five detailed 3D blocks — Bela Vista, Pechincha, North domain, South domain and the Horst (schematic tilting with subordinate grabens) — with real relief, sedimentary stack, sills, dikes, lineaments, field points and wells.",
    "3D regional": "Regional 3D",
    "Panorama 3D do norte de Santa Catarina (Alto Vale, Serra, Itajaí e plataforma), com relevo e batimetria, lineamentos, poços ANP/SAG e a área de Taió — base para a reconstrução cinemática do Gondwana.":
        "3D panorama of northern Santa Catarina (Alto Vale, Serra, Itajaí and shelf), with relief and bathymetry, lineaments, ANP/SAG wells and the Taió area — basis for the kinematic reconstruction of Gondwana.",
    "Identidade visual": "Visual identity",
    "Vermelho reservado para intrusões e condutos magmáticos; azuis para as unidades sedimentares e a interface. Tipografia: Montserrat (títulos), Inter (texto) e IBM Plex Mono (dados).":
        "Red is reserved for intrusions and magmatic conduits; blues for the sedimentary units and the interface. Typography: Montserrat (headings), Inter (text) and IBM Plex Mono (data).",
    # ---------------- hub (linha original) ----------------
    "Taió Plumbing System — Modelos 3D/2D": "Taió Plumbing System — 3D/2D Models",
    "Mapa em tela cheia com zoom/pan contínuo (Leaflet): pontos de campo, mapa geológico real (CPRM), sill/dique, dados estruturais e camadas de referência (rios/estradas/localidades).":
        "Full-screen map with continuous zoom/pan (Leaflet): field points, real geological map (CPRM), sill/dike, structural data and reference layers (rivers/roads/localities).",
    "Cubão 3D com topografia real, corpos intrusivos, formações sedimentares e ferramenta de corte com 4 direções. Modos de cor: hipsometria, geologia real (CPRM) e satélite.":
        "3D block with real topography, intrusive bodies, sedimentary formations and a cutting tool with 4 directions. Color modes: hypsometry, real geology (CPRM) and satellite.",
    # ---------------- titulos ----------------
    "Webmap Taió — Sistema Alimentador": "Taió Webmap — Feeder System", "Webmap Taió": "Taió Webmap",
    "Dashboard Geoquímico — Taió": "Geochemical Dashboard — Taió", "Dashboard Geoquímico": "Geochemical Dashboard",
    "Seção 2D interativa — Taió Plumbing System": "Interactive 2D section — Taió Plumbing System",
    "Modelo 3D — Taió Plumbing System": "3D Model — Taió Plumbing System", "Modelo 3D": "3D Model",
    "Recorte regional dos furos — Taió Plumbing System": "Regional borehole cutout — Taió Plumbing System",
    "— norte de SC": "— northern SC", "— furos de Taió": "— Taió boreholes", "Recorte regional": "Regional cutout",
    # ---------------- webmap ----------------
    "Mapa base": "Base map", "Geologia Taió": "Taió geology", "Área de Taió": "Taió area",
    "Ligar/desligar toda a camada": "Toggle the whole layer", "Ligar/desligar só este item": "Toggle this item only",
    "Estrutural": "Structural", "Geologia SC": "SC geology", "Estruturas CPRM": "CPRM structures", "Diques CPRM": "CPRM dikes",
    "Falhas (CPRM)": "Faults (CPRM)", "Fraturas (CPRM)": "Fractures (CPRM)", "Lineam. locais": "Local lineam.",
    # ---------------- webmap (2) ----------------
    "— Sistema Alimentador": "— Feeder System", "Sill/Dique": "Sill/Dike", "Panorama regional": "Regional panorama",
    "Legenda (clique p/ ligar/desligar)": "Legend (click to toggle)", "Geologia regional (CPRM SC)": "Regional geology (CPRM SC)",
    "Estruturas CPRM (falhas/fraturas)": "CPRM structures (faults/fractures)", "Falha": "Fault", "Fratura": "Fracture",
    "Dobra / outra": "Fold / other", "Dique CPRM": "CPRM dike", "Alto-Ti": "High-Ti", "Baixo-Ti": "Low-Ti",
    "Dados estruturais": "Structural data", "Positivo": "Positive", "Negativo": "Negative", "Rios": "Rivers", "Rio": "River",
    "Estradas": "Roads", "Estrada": "Road", "Localidades": "Localities", "Localidade": "Locality",
    # ---------------- dashboard ----------------
    "Lista de dados": "Data list", "Buscar por nome, litologia...": "Search by name, lithology...", "Amostra de referência": "Reference sample",
    "Corpos intrusivos — área, volume & classificação": "Intrusive bodies — area, volume & classification", "Área": "Area", "Polígonos": "Polygons",
    "Classificação Ti": "Ti classification", "Classificação de Ti": "Ti classification",
    "Coluna estratigráfica estimada (furo virtual)": "Estimated stratigraphic column (virtual borehole)",
    "Selecione um ponto na lista ou no mapa para ver o empilhamento esperado ali.": "Select a point in the list or on the map to see the expected stack there.",
    "TAS — Total Álcalis vs Sílica": "TAS — Total Alkali vs Silica", "basáltico": "basaltic", "Tefrítico": "Tephritic", "Fonolítico": "Phonolitic",
    "Sub-alcalino/Toleiítico": "Sub-alkaline/Tholeiitic", "AFM — Álcalis / FeOt / MgO": "AFM — Alkalis / FeOt / MgO",
    "Toleítico": "Tholeiitic", "Cálcio-alcalino": "Calc-alkaline",
    "Critérios de Peate et al. (1992) — 12 critérios": "Peate et al. (1992) criteria — 12 criteria",
    "faixas = janela de cada magma-tipo · pontos = amostras": "bands = window of each magma type · points = samples",
    "Matrizes de conformidade (Peate et al., 1992)": "Conformity matrices (Peate et al., 1992)",
    "pontos = nº de critérios (0–12) dentro da janela de cada magma-tipo do grupo · ordenado pela melhor pontuação":
        "points = number of criteria (0–12) within the window of each group magma type · sorted by best score",
    "ETR e discriminação tectônica": "REE and tectonic discrimination",
    "normalização: manto primitivo, McDonough & Sun (1995) · só amostras com os 14 ETR analisados":
        "normalization: primitive mantle, McDonough & Sun (1995) · only samples with all 14 REE analyzed",
    "Discriminação tectônica — Ti/V (Shervais, 1982)": "Tectonic discrimination — Ti/V (Shervais, 1982)",
    "linhas = razões Ti/V 10, 20, 50 e 100 · Ti = TiO₂ × 5990": "lines = Ti/V ratios 10, 20, 50 and 100 · Ti = TiO₂ × 5990",
    "Diagramas de Harker": "Harker diagrams", "Distribuição por litologia": "Distribution by lithology",
    "Óxidos maiores (% em peso)": "Major oxides (wt%)", "Elementos traço (ppm)": "Trace elements (ppm)",
    "Mín": "Min", "Máx": "Max", "Média": "Mean", "Média Alto-Ti": "Mean High-Ti", "Média Baixo-Ti": "Mean Low-Ti", "Distribuição": "Distribution",
    "Faixa vai do mínimo ao máximo observado ·": "Range goes from the observed minimum to the maximum ·", "média ·": "mean ·",
    "mediana · médias por classificação Ti calculadas só sobre as amostras de cada grupo": "median · means by Ti classification computed only over the samples of each group",
    "Campo (Taió)": "Field (Taió)", "Geoquímica (amostras brutas)": "Geochemistry (raw samples)",
    "Tema: Escuro": "Theme: Dark", "Tema: Claro": "Theme: Light",
    # ---------------- dashboard (2) ----------------
    "Nome": "Name", "Litologia": "Lithology", "Alto": "High", "Baixo": "Low", "dique": "dike",
    "Furo (Soleira Bela Vista)": "Borehole (Bela Vista sill)", "Corpo": "Body", "Soleira (sill)": "Sill",
    "Picrobasalto": "Picrobasalt", "Basalto": "Basalt", "Andesito": "Andesite", "Dacito": "Dacite", "Riolito": "Rhyolite",
    "Traqui-": "Trachy-", "basalto": "basalt", "Traquiandesito": "Trachyandesite", "andesito": "andesite", "Traquito": "Trachyte",
    "Traquidacito": "Trachydacite", "Basanito": "Basanite", "Fono-": "Phono-", "Tefrito": "Tephrite", "Fonolito": "Phonolite",
    "Foiditos": "Foidites", "Alcalino": "Alkaline", "Metaluminoso": "Metaluminous", "Peraluminoso": "Peraluminous", "Peralcalino": "Peralkaline",
    "Elementos terras raras": "Rare earth elements", "Amostra / manto primitivo": "Sample / primitive mantle", "Elemento": "Element",
    "Escuro (CartoDB Dark)": "Dark (CartoDB Dark)", "Rico (CartoDB Voyager)": "Rich (CartoDB Voyager)",
    # ---------------- secao 2D ----------------
    "Linha de corte": "Cut line", "Horizontal (O↔L)": "Horizontal (W↔E)", "Diagonal (SO↔NE)": "Diagonal (SW↔NE)", "Vertical (S↔N)": "Vertical (S↔N)",
    "Diagonal (SE↔NO)": "Diagonal (SE↔NW)", "Traçado A (SO↔NE)": "Trace A (SW↔NE)", "Traçado B (N↔S)": "Trace B (N↔S)",
    "Traçado C (L↔O)": "Trace C (E↔W)", "Traçado D (L↔O)": "Trace D (E↔W)", "Todos os traçados": "All traces",
    "Geologia (atualizado)": "Geology (updated)", "Auto (preencher)": "Auto (fill)", "1× (real)": "1× (true scale)",
    "Posição do corte": "Cut position", "ou clique no mapa": "or click on the map",
    "Distância ao longo da seção (km)": "Distance along the section (km)", "Mapa (clique p/ mover)": "Map (click to move)",
    "Seção transversal": "Cross-section", "Voltar à seção": "Back to the section",
    "Estrutura": "Structure", "Vista 3D": "3D view", "Exagero vertical (1x = escala real)": "Vertical exaggeration (1x = true scale)",
    # ---------------- zooms ----------------
    "Recorte": "Area", "(C) Domínio norte": "(C) North domain", "(D) Domínio sul": "(D) South domain",
    "Sem corte": "No cut", "Leste–Oeste (X)": "East–West (X)", "Norte–Sul (Y)": "North–South (Y)", "Inverter lado": "Flip side",
    "Subir / descer": "Raise / lower", "Planos de falha": "Fault planes", "Traços": "Traces", "Rótulos": "Labels",
    "Recorte regional (furos) ↗": "Regional cutout (boreholes) ↗", "Base (não modelada)": "Base (not modeled)",
    "Falhas do horst": "Horst faults", "Falhas subordinadas (grabens)": "Subordinate faults (grabens)",
    "Limite do horst (baixo)": "Horst boundary (low)", "Falha do horst (plano)": "Horst fault (plane)",
    "Falha subordinada do graben (plano)": "Graben subordinate fault (plane)",
    # ---------------- regional furos ----------------
    "Bloco (unidades)": "Block (units)", "Superfícies das unidades": "Unit surfaces", "Área / raio": "Area / radius", "Lineam. locais": "Local lineam.",
    "Superfícies indicativas: extrapolação do modelo regional de Taió (sem calibração nos poços — a tabela ANP não traz topos/litologia).":
        "Indicative surfaces: extrapolation of the Taió regional model (not calibrated on the wells — the ANP table has no tops/lithology).",
    "Poço (boca → fundo)": "Well (wellhead → bottom)", "Bocas dos poços": "Wellheads", "Fundo do poço (TD)": "Well bottom (TD)",
    "Poços no recorte": "Wells in the cutout", "Fundo (cota)": "Bottom (elevation)",
    "Cota do fundo = relevo (Terrain Tiles) na boca − profundidade total. A tabela ANP não informa topos de formação nem litologia, por isso o embasamento e as unidades não são amarrados aos poços aqui. Para calibrar, preencha":
        "Bottom elevation = relief (Terrain Tiles) at the wellhead − total depth. The ANP table gives no formation tops or lithology, so the basement and units are not tied to the wells here. To calibrate, fill in",
    "(poco, formacao, prof_topo_m) e regenere.": "(poco, formacao, prof_topo_m) and regenerate.",
    # ---------------- panorama ----------------
    "Satélite": "Satellite", "Hipsometria + batimetria": "Hypsometry + bathymetry", "Lineamentos": "Lineaments", "Corpos / Taió": "Bodies / Taió",
    "Oblíqua": "Oblique", "Planta": "Plan", "Perfil O→L": "Profile W→E", "Perfil S→N": "Profile S→N", "Direções": "Directions", "Rosetas": "Rosettes",
    "Buffer de 5 km (Taió)": "5 km buffer (Taió)", "Direções dos lineamentos — comparar": "Lineament directions — compare",
    "Roseta 1": "Rosette 1", "Roseta 2": "Rosette 2", "Panorama inteiro": "Whole panorama", "Taió + buffer de 5 km": "Taió + 5 km buffer",
    "Lineamentos locais (+)": "Local lineaments (+)", "Lineamentos locais (−)": "Local lineaments (−)",
    "SO": "SW", "NO": "NW", "L": "E", "O": "W",
    "Direção média:": "Mean direction:", "Classe dominante:": "Dominant class:", "Direção preferencial": "Preferred direction",
    "Direção subordinada": "Subordinate direction", "Limpar": "Clear", "mesma escala radial nas duas": "same radial scale on both",
    "Cada roseta tem seus próprios conjuntos (marque o que quer comparar) e sua própria seleção. Roseta por comprimento (km) em classes de 10°, simétrica (0–180°).":
        "Each rosette has its own sets (tick what you want to compare) and its own selection. Rosette by length (km) in 10° classes, symmetric (0–180°).",
    "Preferencial": "Preferred", "= classe de maior comprimento (±10°);": "= class with the greatest length (±10°);", "subordinada": "subordinate",
    "= a maior classe a pelo menos 30° da preferencial. A seleção da roseta 1 aparece em": "= the largest class at least 30° from the preferred one. Rosette 1's selection appears in",
    "branco": "white", "no 3D e a da roseta 2 em": "in the 3D view and rosette 2's in", "amarelo": "yellow",
    "; o restante dos conjuntos marcados fica em cinza.": "; the remaining selected sets stay grey.",
}

RX = [
    [r"1 wells", "", "1 well"],
    [r"^Opacidade: ", "", "Opacity: "],
    [r"^Corte \((.*?)\) em ([XY]): ", "", "Cut ($1) at $2: "],
    [r"^Média: ", "", "Mean: "],
    [r"^(\d+) de (\d+) registros$", "", "$1 of $2 records"],
    [r"^Conformidade com os 6 critérios de Peate — (.*?) \((\d+) amostras\)$", "", "Conformity with the 6 Peate criteria — $1 ($2 samples)"],
    [r"Padrões de ETR normalizados ao manto primitivo \((\d+) amostras\)", "", "REE patterns normalized to primitive mantle ($1 samples)"],
    [r"^Apanhado estatístico — elementos químicos \((\d+) amostras\)", "", "Statistical summary — chemical elements ($1 samples)"],
    [r"^(\d+) amostras \(QMC_TAIO_TODOS\) · campos de referência digitalizados aproximados", "", "$1 samples (QMC_TAIO_TODOS) · approximate digitized reference fields"],
    [r"^Raio dos (\d+) poços \((\d+) km\)$", "", "Radius of the $1 wells ($2 km)"],
    [r"^Litologia: ", "", "Lithology: "], [r"^Tipo: ", "", "Type: "], [r"^Qualidade: bom$", "", "Quality: good"],
    [r"^Qualidade: revisar$", "", "Quality: to review"], [r"^Qualidade: recuperado_medidas_TI$", "", "Quality: recovered TI measurements"],
    [r"^Qualidade: ", "", "Quality: "], [r"^Geoquímica: Sim \(Alto\)", "", "Geochemistry: Yes (High)"], [r"^Geoquímica: Sim \(Baixo\)", "", "Geochemistry: Yes (Low)"],
    [r"^Geoquímica: ", "", "Geochemistry: "], [r"^Classificação: ", "", "Classification: "], [r"^Formação: ", "", "Formation: "],
    [r"^Azimute/Strike: ", "", "Azimuth/Strike: "], [r"^Azimute: ", "", "Azimuth: "], [r"^Comprimento: ", "", "Length: "],
    [r"^Formação predominante: ", "", "Predominant formation: "], [r"^Profundidade: ", "", "Depth: "],
    [r"^Distância: ", "", "Distance: "], [r"^Elevação: ", "", "Elevation: "], [r"^Espessura: ", "", "Thickness: "],
]

FRAG = [
    ['Soleira Alto-Ti', 'High-Ti sill'], ['Soleira Baixo-Ti', 'Low-Ti sill'], ['Finger Alto-Ti', 'High-Ti finger'], ['Dique Alto-Ti', 'High-Ti dike'], ['Dique Baixo-Ti', 'Low-Ti dike'], ['Dique sem classe', 'Unclassified dike'], ['Área mapeada por classe:', 'Mapped area by class:'],
    ["sill_diabasio_cprm", "diabase sill (CPRM)"], ["sill_diabasio", "diabase sill"], ["dique_cprm", "dike (CPRM)"],
    ["encaixante_sedimentar", "host rock (sedimentary)"], ["encaixante_rio_bonito", "host rock — Rio Bonito"],
    ["encaixante_serra_alta", "host rock — Serra Alta"], ["encaixante_teresina", "host rock — Teresina"],
    ["encaixante_palermo", "host rock — Palermo"], ["encaixante_irati", "host rock — Irati"], ["Alto-Ti", "High-Ti"], ["Baixo-Ti", "Low-Ti"],
    ["afloramento_descritivo", "descriptive outcrop"], ["atitude_acamamento", "bedding attitude"], ["atitude_de_contato", "contact attitude"],
    ["bloco_rolado_ou_transportado", "rolled/transported block"], ["contato_litologico", "lithological contact"],
    ["estrutura_interna_intrusao", "intrusion internal structure"], ["feicao_estrutural_secundaria", "secondary structural feature"],
    ["ponto_catalogo_sem_descricao", "catalog point without description"],
    ["Leste-Oeste", "East-West"], ["Oeste-Leste", "West-East"], ["Norte-Sul", "North-South"], ["Sul-Norte", "South-North"],
    ["(esquemático)", "(schematic)"], ["Domínio norte", "North domain"], ["Domínio sul", "South domain"],
    ["pontos de campo", "field points"], ["amostras de geoquímica", "geochemistry samples"], [" poços", " wells"], [" poço", " well"],
    ["Relevo/batimetria", "Relief/bathymetry"], ["satélite:", "satellite:"], ["área ≈", "area ≈"], [" lineamentos", " lineaments"],
    ["Conjuntos marcados", "Selected sets"], ["% em peso", "wt%"], ["% peso", "wt%"], ["amostras", "samples"], ["amostra", "sample"],
    ["critérios", "criteria"], ["s/ período", "no period"], ["s/ dado", "n/a"],
    ["Depósitos colúvio-aluvionares", "Colluvial-alluvial deposits"], ["Depósitos aluvionares", "Alluvial deposits"],
    ["Depósitos de planície de maré arenosos", "Sandy tidal-flat deposits"], ["Gnaisses Granulíticos", "Granulitic Gneisses"],
    ["Granito ", "Granite "], ["rítmica", "rhythmic"], ["pelítica", "pelitic"],
]

# bloco plumbing system + cards novos
DICT.update({
    'Modelo Plumbing System — Taió': 'Plumbing System Model — Taió',
    'Modelo Plumbing System': 'Plumbing System Model',
    '— Taió': '— Taió',
    'Passo': 'Step',
    '1 · Mapa': '1 · Map',
    '2 · Baixo-Ti (1º)': '2 · Low-Ti (1st)',
    '3 · Alto-Ti corta': '3 · High-Ti cuts',
    'Grupo': 'Group',
    'Nível': 'Level',
    'Mapeado': 'Mapped',
    'Inferido': 'Inferred',
    'Hipótese': 'Hypothesis',
    'Relevo': 'Relief',
    'Rochas': 'Rocks',
    'Topo': 'Top',
    'Lado oposto': 'Opposite side',
    'Perfil': 'Profile',
    'Legenda': 'Legend',
    'Como ler': 'How to read',
    'Carregando o bloco…': 'Loading the block…',
    '(fontes diferentes, interpretação do autor)': "(different sources, author's interpretation)",
    'Contorno branco:': 'White outline:',
    'corpo com amostra. Sem contorno, a classe é por associação': 'sampled body. Without outline, the class is by association',
    'Amostra de geoquímica': 'Geochemistry sample',
    '= opaco ·': '= opaque ·',
    '= diques rasos mais escuros ·': '= darker shallow dikes ·',
    '= translúcido e liso': '= translucent and smooth',
    'Anel magenta:': 'Magenta ring:',
    'contato de mapa entre as classes, a verificar em campo': 'map contact between the classes, to be checked in the field',
    'A ordem (Alto-Ti corta Baixo-Ti) é uma hipótese de trabalho, ainda sem observação que a confirme.': 'The order (High-Ti cutting Low-Ti) is a working hypothesis, with no observation confirming it yet.',
    'Os cortes em profundidade ocorrem entre formas esquemáticas. Modelo esquemático: a forma e a profundidade abaixo da superfície não são medidas, e a figura não serve para medir espessuras. *Esquemáticos. Texturas geradas por IA, ilustrativas.': 'The cuts at depth occur between schematic shapes. Schematic model: shape and depth below the surface are not measured, and the figure cannot be used to measure thicknesses. *Schematic. AI-generated, illustrative textures.',
    'Itararé*': 'Itararé*',
    'Embasamento*': 'Basement*',
    'Modelo Plumbing System ': 'Plumbing System Model ',
    'Bloco 3D do sistema intrusivo com dois grupos de magma (Alto-Ti e Baixo-Ti): topo com a cobertura geológica mapeada e, em profundidade, um modelo esquemático e interpretativo dos condutos. A ordem de corte é uma hipótese de trabalho.': '3D block of the intrusive system with two magma groups (High-Ti and Low-Ti): mapped geological cover on top and, at depth, a schematic and interpretive model of the conduits. The cross-cutting order is a working hypothesis.',
    'GeoWorld': 'GeoWorld',
    'Globo interativo com vulcões, limites e nomes de placas, zonas tectônicas ordenadas por momento sísmico e linhas de costa reconstruídas de 0 a 150 Ma.': 'Interactive globe with volcanoes, plate boundaries and names, tectonic zones ranked by seismic moment and reconstructed coastlines from 0 to 150 Ma.',
    'Amostra de geoquímica.': 'Geochemistry sample.',
    'A maioria dos corpos não tem amostra: a classe deles é por associação': 'Most bodies have no sample: their class is by association',
    'Face de corte do modelo ': 'Model cut face ',
    'Inverter lado': 'Flip side',
    'Laterais': 'Sides',
    'Listrado nas laterais:': 'Striped on the sides:',
    'projeção dos corpos de dentro do bloco. Eles não afloram nessas faces': 'projection of the bodies inside the block. They do not crop out on these faces',
    'Projeção dos corpos': 'Body projection',
    'Corpos nas laterais': 'Bodies on the sides',
    'Corpos saindo das laterais:': 'Bodies emerging from the sides:',
    'extrapolação esquemática dos corpos a menos de 7 km de cada face (5 km atrás do plano de corte). Não são afloramento nem interseção com a face': 'schematic extrapolation of the bodies within 7 km of each face (5 km behind the cut plane). They are neither outcrop nor intersection with the face',
    'Pelos dois centros': 'Through both centres',
    'Sem corte': 'No cut',
    'Leste–Oeste': 'East–West',
    'Norte–Sul': 'North–South',
    'esquemático': 'schematic',
    ': as camadas e os corpos em profundidade não são medidos. Não é uma seção geológica obtida de dados de subsuperfície.': ': the layers and the bodies at depth are not measured. This is not a geological section derived from subsurface data.',
})

# modelo evolutivo
DICT.update({
    'Modelo Evolutivo — Taió': 'Evolution Model — Taió',
    'Modelo Evolutivo': 'Evolution Model',
    'Ver por dentro': 'See inside',
    'Etapa': 'Stage',
    '▶ Rodar': '▶ Play',
    '❚❚ Pausar': '❚❚ Pause',
    'Linha do tempo': 'Timeline',
    'Velocidade': 'Speed',
    'Carregando o modelo…': 'Loading the model…',
    ': primeiro pulso': ': first pulse',
    ': segundo pulso, passa por cima do primeiro': ': second pulse, overprints the first',
    'do Alto-Ti': 'of the High-Ti',
    'Brilho claro': 'Bright glow',
    ': magma avançando, depois esfria': ': advancing magma, then cooling',
    'Teresina**': 'Teresina**',
    'A sequência é uma hipótese de trabalho, ainda sem observação que a confirme.': 'The sequence is a working hypothesis, with no observation confirming it yet.',
    'Formas, profundidades e tempos são esquemáticos. Nas faces aparecem projetados corpos próximos: até 9 km de cada lado do corte e 7 km atrás das laterais. *Esquemáticos. **O que fica acima do relevo atual (depois erodido) é esquemático e sem espessura medida. Texturas geradas por IA, ilustrativas.': 'Shapes, depths and times are schematic. Nearby bodies are projected onto the faces: up to 9 km on each side of the cut and 7 km behind the sides. *Schematic. **Everything above the present relief (later eroded) is schematic, with no measured thickness. AI-generated, illustrative textures.',
    '0 · Sedimentar': '0 · Sedimentary',
    'Pacote sedimentar': 'Sedimentary pile',
    'Antes do magmatismo: só as camadas sedimentares, sem o relevo de hoje.': 'Before the magmatism: only the sedimentary layers, without the present-day relief.',
    '1 · Baixo-Ti diques': '1 · Low-Ti dikes',
    'Baixo-Ti: diques': 'Low-Ti: dikes',
    'O primeiro magma sobe por condutos e diques.': 'The first magma rises through conduits and dikes.',
    '2 · Baixo-Ti soleiras': '2 · Low-Ti sills',
    'Baixo-Ti: soleiras': 'Low-Ti: sills',
    'Entre as camadas, o magma se espalha e abre soleiras.': 'Between the layers, the magma spreads and opens sills.',
    '3 · Alto-Ti diques': '3 · High-Ti dikes',
    'Alto-Ti: diques': 'High-Ti: dikes',
    'Um segundo pulso, de outra fonte, sobe e corta o primeiro.': 'A second pulse, from another source, rises and cuts the first.',
    '4 · Alto-Ti soleiras': '4 · High-Ti sills',
    'Alto-Ti: soleiras': 'High-Ti: sills',
    'O Alto-Ti abre suas próprias soleiras.': 'The High-Ti magma opens its own sills.',
    '5 · Alto-Ti fingers': '5 · High-Ti fingers',
    'Alto-Ti: fingers': 'High-Ti: fingers',
    'Das bordas das soleiras avançam línguas de magma, os fingers.': 'Tongues of magma, the fingers, advance from the sill margins.',
    '6 · Erosão': '6 · Erosion',
    'Erosão até o relevo atual': 'Erosion down to the present relief',
    'A cobertura é removida e os corpos ficam expostos, como hoje.': 'The cover is removed and the bodies are exposed, as today.',
})

# modelo evolutivo: etapa das camaras
DICT.update({
    '1 · Câmaras': '1 · Chambers',
    'Câmaras magmáticas': 'Magma chambers',
    'Na base se formam as câmaras, uma de cada grupo de magma.': 'The chambers form at the base, one for each magma group.',
    '2 · Baixo-Ti diques': '2 · Low-Ti dikes',
    'Da sua câmara, o primeiro magma sobe por condutos e diques.': 'From its chamber, the first magma rises through conduits and dikes.',
    '3 · Baixo-Ti soleiras': '3 · Low-Ti sills',
    '4 · Alto-Ti diques': '4 · High-Ti dikes',
    'Da outra câmara sobe um segundo pulso, que corta o primeiro.': 'From the other chamber rises a second pulse, which cuts the first.',
    '5 · Alto-Ti soleiras': '5 · High-Ti sills',
    '6 · Alto-Ti fingers': '6 · High-Ti fingers',
    '7 · Erosão': '7 · Erosion',
})

# modelo evolutivo: subida em degraus
DICT.update({
    '2 · Baixo-Ti': '2 · Low-Ti',
    '3 · Alto-Ti': '3 · High-Ti',
    '4 · Fingers': '4 · Fingers',
    '5 · Erosão': '5 · Erosion',
    'Da sua câmara, o primeiro magma sobe até o Itararé.': 'From its chamber, the first magma rises to the Itararé.',
    'No Itararé, o magma se espalha entre as camadas.': 'In the Itararé, the magma spreads between the layers.',
    'Da soleira, um novo dique sobe até o Rio Bonito.': 'From the sill, a new dike rises to the Rio Bonito.',
    'No Rio Bonito se abre mais uma soleira.': 'Another sill opens in the Rio Bonito.',
    'O magma segue subindo até o Irati.': 'The magma keeps rising to the Irati.',
    'No Irati se abre mais uma soleira.': 'Another sill opens in the Irati.',
    'Os diques chegam à parte mais rasa.': 'The dikes reach the shallowest part.',
    'Abrem-se as soleiras de cima, as que hoje afloram.': 'The upper sills open, the ones that crop out today.',
    'Da outra câmara, um segundo pulso sobe e corta o primeiro.': 'From the other chamber, a second pulse rises and cuts the first.',
    'Baixo-Ti · degrau 1: dique': 'Low-Ti · step 1: dike',
    'Baixo-Ti · degrau 1: soleira': 'Low-Ti · step 1: sill',
    'Baixo-Ti · degrau 2: dique': 'Low-Ti · step 2: dike',
    'Baixo-Ti · degrau 2: soleira': 'Low-Ti · step 2: sill',
    'Baixo-Ti · degrau 3: dique': 'Low-Ti · step 3: dike',
    'Baixo-Ti · degrau 3: soleira': 'Low-Ti · step 3: sill',
    'Baixo-Ti · degrau 4: dique': 'Low-Ti · step 4: dike',
    'Baixo-Ti · degrau 4: soleira': 'Low-Ti · step 4: sill',
    'Alto-Ti · degrau 1: dique': 'High-Ti · step 1: dike',
    'Alto-Ti · degrau 1: soleira': 'High-Ti · step 1: sill',
    'Alto-Ti · degrau 2: dique': 'High-Ti · step 2: dike',
    'Alto-Ti · degrau 2: soleira': 'High-Ti · step 2: sill',
    'Alto-Ti · degrau 3: dique': 'High-Ti · step 3: dike',
    'Alto-Ti · degrau 3: soleira': 'High-Ti · step 3: sill',
    'Alto-Ti · degrau 4: dique': 'High-Ti · step 4: dike',
    'Alto-Ti · degrau 4: soleira': 'High-Ti · step 4: sill',
})

# reconstrucao regional
DICT.update({
    'Reconstrução Regional — Taió': 'Regional Reconstruction — Taió',
    'Reconstrução Regional': 'Regional Reconstruction',
    'Momento': 'Moment',
    'Seguir Taió': 'Follow Taió',
    'Aproximar': 'Zoom in',
    'Afastar': 'Zoom out',
    'Linha do tempo, de 300 milhões de anos até hoje': 'Timeline, from 300 million years ago to today',
    'Globo com as placas na idade escolhida e a posição de Taió': 'Globe with the plates at the chosen age and the position of Taió',
    'Terras atuais (referência)': 'Present-day land (reference)',
    'Crosta continental': 'Continental crust',
    'Taió e o caminho que fez': 'Taió and the path it took',
    'Etendeka (Namíbia)': 'Etendeka (Namibia)',
    'Modelo de placas de Merdith et al. (2021), CC BY 4.0. Os contornos são os de hoje girados junto com as placas:': 'Plate model of Merdith et al. (2021), CC BY 4.0. The outlines are present-day ones rotated with the plates:',
    'não são as costas nem os mares da época': 'they are not the coasts or seas of the time',
    '. A latitude é mais confiável que a longitude, e a incerteza cresce com a idade. Idades das unidades aproximadas.': '. Latitude is more reliable than longitude, and uncertainty grows with age. Unit ages are approximate.',
    'Itararé': 'Itararé',
    'Irati': 'Irati',
    'Intrusões': 'Intrusions',
    'Hoje': 'Today',
    'Grupo Itararé': 'Itararé Group',
    'Formação Irati': 'Irati Formation',
    'Magmatismo Serra Geral': 'Serra Geral magmatism',
    'Depósitos com influência glacial, no fim do Carbonífero. Base do pacote sedimentar do bloco.': "Glacially influenced deposits, at the end of the Carboniferous. Base of the block's sedimentary pile.",
    'Folhelhos e calcários de um mar interior. O réptil Mesosaurus ocorre aqui e na África.': 'Shales and limestones of an inland sea. The reptile Mesosaurus occurs here and in Africa.',
    'Soleiras e diques entram nas camadas, no começo da separação entre América do Sul e África.': 'Sills and dikes intrude the layers, as South America and Africa begin to separate.',
    'O Atlântico Sul está aberto e a erosão expôs as intrusões de Taió.': 'The South Atlantic is open and erosion has exposed the Taió intrusions.',
})
DICT.update({
    'Do Itararé ao Irati': 'From the Itararé to the Irati',
    'Acumulam-se o Itararé, o Rio Bonito e o Palermo.': 'The Itararé, Rio Bonito and Palermo units accumulate.',
    'Do Irati às intrusões': 'From the Irati to the intrusions',
    'Ainda unidos à África, os terrenos de Taió derivam para o norte.': 'Still joined to Africa, the Taió terrain drifts northwards.',
    'Das intrusões até hoje': 'From the intrusions to today',
    'Província Magmática do Atlântico Central (CAMP)': 'Central Atlantic Magmatic Province (CAMP)',
    'Magmatismo de ~201 Ma, na região do futuro Atlântico Central. Poligonais desenhadas pelo autor.': 'Magmatism at ~201 Ma, in the region of the future Central Atlantic. Polygons drawn by the author.',
    'Do Irati ao CAMP': 'From the Irati to the CAMP',
    'Do CAMP ao Paraná–Etendeka': 'From the CAMP to Paraná–Etendeka',
    'Do Paraná–Etendeka até hoje': 'From Paraná–Etendeka to today',
    'O Atlântico Sul se abre e Etendeka se afasta.': 'The South Atlantic opens and Etendeka moves away.',
})

# UX (Miller): textos do painel de rosetas do Panorama 3D, que agora tem secoes recolhiveis e ajuda atras do "?"
DICT.update({
    "Direções dos lineamentos": "Lineament directions", "Conjuntos": "Sets", "Limpar seleção": "Clear selection",
    "Ajuda": "Help",
})
RX.append([r"^(\d+) de (\d+)$", "", "$1 of $2"])
RX.append([r"^Restaurar padrão \((\d+)\)$", "", "Restore defaults ($1)"])
DICT.update({"Volta textura, exagero, camadas e rosetas ao padrão": "Resets texture, exaggeration, layers and rosettes to default"})
DICT.update({"Legenda": "Legend", "Exagero vertical": "Vertical exaggeration"})
DICT.update({"Volta cor, camadas, estruturas, exagero e tema ao padrão": "Resets colour, layers, structures, exaggeration and theme to default"})

DICT.update({"Anéis": "Rings", "Liga ou desliga os anéis magenta de contato": "Shows or hides the magenta contact rings"})

DICT.update({
    "Corpos intrusivos — área e volume": "Intrusive bodies — area and volume",
    "Tipo": "Type", "Finger": "Finger", "Total": "Total",
    "Área (km²)": "Area (km²)", "Volume (km³)": "Volume (km³)", "% do volume": "% of volume",
    "Volume estimado. Soleira e finger: topografia real menos o topo da Serra Alta, com piso de 27 m. Dique: espessura mediana de campo de 6 m × área. Área digitalizada em planta (litologia atualizada).":
        "Estimated volume. Sill and finger: real topography minus the top of the Serra Alta, with a 27 m floor. Dike: median field thickness of 6 m × area. Area digitized in plan view (updated lithology).",
})
RX.append([r"^Volume: ([\d.]+) % Alto-Ti · ([\d.]+) % Baixo-Ti$", "", "Volume: $1 % High-Ti · $2 % Low-Ti"])

DICT.update({
    "Seção 2D livre — Taió Plumbing System": "Free 2D section — Taió Plumbing System",
    "Seção 2D livre": "Free 2D section", "Desenhar": "Draw", "Concluir": "Finish", "Mostrar": "Show",
    "Corredor": "Corridor", "Mesma escala nas duas": "Same scale on both",
    "Traçados prontos…": "Ready-made lines…", "Traçado pronto": "Ready-made line",
    "Traçado A": "Line A", "Traçado B": "Line B", "Traçado C": "Line C", "Traçado D": "Line D",
    "Inverter o sentido": "Reverse direction", "Relevo": "Terrain",
    "Geoquímica Alto-Ti": "High-Ti geochemistry", "Geoquímica Baixo-Ti": "Low-Ti geochemistry",
    "Distância (km)": "Distance (km)", "Cota (m)": "Elevation (m)",
})

DICT.update({
    "Seção 2D ↗": "2D section ↗",
    "Abre a Seção 2D livre: você traça até duas seções sobre o mapa": "Opens the free 2D section: draw up to two sections on the map",
    "Seção 2D livre": "Free 2D section",
    "Duas seções 2D traçadas por você sobre o mapa (retas ou com vértices), com relevo, camadas sedimentares, intrusivas, estruturas CPRM, pontos de campo e geoquímica projetados no corredor. Exporta a figura com legenda.": "Two 2D sections you draw on the map (straight or with vertices), showing relief, sedimentary layers, intrusives, CPRM structures, and field and geochemistry points projected within a corridor. Exports the figure with a legend.",
})

# --- Dashboard: estruturas (estereograma e rosetas) ---
DICT.update({
    "Estruturas — estereograma e rosetas de direção": "Structures — stereogram and direction rosettes",
    "Medidas de campo (rumo e mergulho) e lineamentos da CPRM. A convenção de rumo é suposta e está escrita no gráfico; rosetas de linhas: comprimento em classes de 10°, na área de estudo + 5 km.":
        "Field measurements (strike and dip) and CPRM lineaments. The strike convention is assumed and is written on the chart; line rosettes: length in 10° classes, study area + 5 km.",
    "Estereograma — polos das medidas de campo": "Stereogram — poles of field measurements",
    "Acamamento sedimentar": "Sedimentary bedding", "Contato soleira–encaixante": "Sill–host-rock contact",
    "Fábrica interna da intrusão": "Internal fabric of the intrusion", "Fratura / falha": "Fracture / fault",
    "Densidade de polos do acamamento (indicativa)": "Bedding pole density (indicative)",
    "Falhas (CPRM)": "Faults (CPRM)", "Fraturas (CPRM)": "Fractures (CPRM)", "Diques (CPRM)": "Dikes (CPRM)",
    "Lineamentos locais (+)": "Local lineaments (+)", "Lineamentos locais (−)": "Local lineaments (−)",
    "Rumo das estruturas de campo": "Strike of field structures",
    "Rumo do acamamento (campo)": "Strike of bedding (field)",
})
for _pt, _en in (("Acamamento sedimentar", "Sedimentary bedding"), ("Contato soleira–encaixante", "Sill–host-rock contact"),
                 ("Fábrica interna da intrusão", "Internal fabric of the intrusion"), ("Fratura / falha", "Fracture / fault")):
    RX.append([r"^" + _pt + r" \(n=(\d+)\)$", "", _en + " (n=$1)"])
RX.append([r"^Projeção equiárea \(Schmidt\), hemisfério inferior · (\d+) medidas de campo \(polos dos planos\)\. .*$", "",
           "Equal-area projection (Schmidt), lower hemisphere · $1 field measurements (poles of the planes). Strike by the right-hand rule: assumed convention, not recorded in the database. White contours = relative density of bedding poles (max = 100), indicative, no significance test."])
RX.append([r"^([\d.]+) km · preferencial (\d+)–(\d+)°$", "", "$1 km · preferred $2–$3°"])
RX.append([r"^([\d.]+) medidas · preferencial (\d+)–(\d+)°$", "", "$1 measurements · preferred $2–$3°"])

# --- Webmap: barra reorganizada e legenda recolhivel ---
DICT.update({
    "Limpar": "Clear", "Desliga todas as camadas": "Turns all layers off", "Mostra ou esconde a legenda": "Shows or hides the legend",
    "Recolhe ou expande a legenda": "Collapses or expands the legend", "clique nos itens p/ ligar/desligar": "click items to toggle",
})
DICT.setdefault("Legenda", "Legend")

# --- Zoom 3D (detalhe) e pagina Horst/Dominio sul ---
DICT.update({
    "Cubo (drone)": "Cube (drone)", "Bela Vista ↗": "Bela Vista ↗", "Setor Norte ↗": "North sector ↗",
    "Cubo geológico interpretado sobre o relevo do drone — Bela Vista": "Interpreted geological cube over the drone relief — Bela Vista",
    "Cubo geológico interpretado sobre o relevo do drone — Setor Norte (pedreira)": "Interpreted geological cube over the drone relief — North sector (quarry)",
    "Horst e Domínio sul ↗": "Horst and South domain ↗", "Zoom 3D (detalhe) ↗": "Zoom 3D (detail) ↗",
    "Zoom 3D — Taió · detalhe": "Zoom 3D — Taió · detail", "Horst e Domínio sul — Taió": "Horst and South domain — Taió",
    "Horst e Domínio sul": "Horst and South domain", "Zoom 3D": "Zoom 3D",
})

DICT.update({
    'Três blocos 3D de detalhe — Bela Vista, Pechincha e Domínio norte — com relevo real, empilhamento sedimentar, soleiras, diques, lineamentos, pontos de campo e poços, mais os cubos geológicos sobre o relevo do drone. O Horst e o Domínio sul ficam em página própria.': 'Three 3D detail blocks — Bela Vista, Pechincha and North domain — with real relief, sedimentary stacking, sills, dikes, lineaments, field points and wells, plus the geological cubes over the drone relief. The Horst and the South domain are on their own page.',
    'Painel com dados geoquímicos do sistema intrusivo de Taió, com visualizações para exploração dos elementos e relações geoquímicas, áreas e volumes dos corpos intrusivos, estereograma e rosetas de direção das estruturas.': 'Panel with geochemical data of the Taió intrusive system, with views to explore elements and geochemical relations, areas and volumes of the intrusive bodies, and a stereogram and direction rosettes of the structures.',
})

DICT.update({
    "Modelo geológico": "Geological model", "Espessura variável": "Variable thickness", "Membros": "Members", "Rejeito das falhas": "Fault throw",
    "0 (sem deslocar)": "0 (no offset)",
    "Espessura das unidades varia de um lado a outro (tendência medida nos poços + variação local hipotética)": "Unit thickness varies laterally (trend measured in wells + hypothetical local variation)",
    "Contatos internos do Rio Bonito (3 membros) e do Irati (2)": "Internal contacts of the Rio Bonito (3 members) and Irati (2)",
    "Deslocamento vertical HIPOTÉTICO das falhas da CPRM — não há rejeito medido": "HYPOTHETICAL vertical offset of the CPRM faults — no throw has been measured",
    "Inverter o lado abatido das falhas (a polaridade é hipótese)": "Flip the down-thrown side of the faults (polarity is a hypothesis)",
})

DICT.update({
    "Papéis (hipótese)": "Roles (hypothesis)",
    "Hipótese conceitual do sistema petrolífero da Bacia do Paraná: Irati gerador, Rio Bonito reservatório, folhelhos e soleiras como selo. Não é dado de Taió.": "Conceptual hypothesis of the Paraná Basin petroleum system: Irati as source rock, Rio Bonito as reservoir, shales and sills as seal. Not Taió data.",
})

DICT.update({
    "Mergulho, variação lateral de espessura e deslocamento das falhas vêm do modelo de camadas do projeto (rejeito hipotético); espessuras e profundidades seguem esquemáticas.": "Dip, lateral thickness variation and fault offset come from the project's layer model (hypothetical throw); thicknesses and depths remain schematic.",
})

DICT.update({
    "Seção regional": "Regional section",
    "— Bacia do Paraná e poços de SC": "— Paraná Basin and SC wells",
    "Mostrar": "Show",
    "As duas": "Both",
    "Bacia (esquema)": "Basin (sketch)",
    "Poços de SC": "SC wells",
    "Seção 2D livre ↗": "Free 2D section ↗",
    "Seção regional ↗": "Regional section ↗",
    "Abre a Seção 2D livre do Taió (escala de detalhe)": "Opens the Taió free 2D section (detail scale)",
    "Seção regional: esquema da Bacia do Paraná e seção dos poços ANP de Santa Catarina": "Regional section: Paraná Basin sketch and ANP well section from Santa Catarina",
})

DICT.update({
    "Panorama 3D do norte de Santa Catarina (Alto Vale, Serra, Itajaí e plataforma), com relevo e batimetria, lineamentos, poços ANP/SAG e a área de Taió — base para a reconstrução cinemática do Gondwana. Com o bloco da Bacia do Paraná (camadas dos poços ANP de SC) e a seção dos poços.": "3D panorama of northern Santa Catarina (Alto Vale, Serra, Itajaí and shelf), with relief and bathymetry, lineaments, ANP/SAG wells and the Taió area — basis for the kinematic reconstruction of Gondwana. With the Paraná Basin block (layers from the ANP wells of Santa Catarina) and the well section.",
    "Modelo fotorealista do sistema intrusivo com dois grupos de magma (Alto-Ti e Baixo-Ti): topo com a cobertura geológica mapeada e, em profundidade, um modelo esquemático e interpretativo dos condutos (texturas geradas por IA, ilustrativas). A ordem de corte é uma hipótese de trabalho. Leva ao Modelo Evolutivo (animação da colocação das intrusivas).": "Photorealistic model of the intrusive system with two magma groups (High-Ti and Low-Ti): mapped geological cover on top and, at depth, a schematic and interpretive model of the conduits (AI-generated textures, illustrative). The cutting order is a working hypothesis. Leads to the Evolutionary Model (animation of the intrusion emplacement).",
    "Paleomapa animado de onde estava Taió de 300 Ma até hoje, a partir de um modelo global de placas, com a correlação exploratória Paraná–Etendeka.": "Animated palaeomap of where Taió was from 300 Ma to today, from a global plate model, with the exploratory Paraná–Etendeka correlation.",
    "Modelo Evolutivo ↗": "Evolutionary Model ↗",
    "Seção regional ↗": "Regional section ↗",
    "Seção regional: esquema da Bacia do Paraná e poços ANP de Santa Catarina": "Regional section: Paraná Basin sketch and ANP wells from Santa Catarina",
    "Recorte 3D dos furos ↗": "3D wells cutout ↗",
    "Recorte 3D regional dos furos (relevo, poços e superfícies indicativas)": "Regional 3D wells cutout (relief, wells and indicative surfaces)",
})

DICT.update({
    "Bloco": "Block",
    "Camadas da bacia": "Basin layers",
    "Abrir seção dos poços": "Open the well section",
    "Mostra as camadas da Bacia do Paraná nas paredes do bloco (poços ANP; abaixo do fundo dos poços, só esquema)": "Shows the Paraná Basin layers on the block walls (ANP wells; below the well bottoms, sketch only)",
    "Tira a metade sul do terreno e mostra a seção dos poços ANP de SC (cortina)": "Removes the southern half of the terrain and shows the ANP well section of SC (curtain)",
    "Bloco da bacia: camadas dos 11 poços ANP de SC projetadas numa reta (azimute 106°) e estendidas na perpendicular a ela; entre poços é interpolação linear; abaixo do fundo dos poços, só esquema (Milani e Zalán, 1998); a leste dos poços, sem controle.": "Basin block: layers of the 11 ANP wells of SC projected onto a line (azimuth 106°) and extended perpendicular to it; between wells it is linear interpolation; below the well bottoms, sketch only (Milani and Zalán, 1998); east of the wells, no control.",
    "Embasamento (poços)": "Basement (wells)",
    "Sem controle (esquema de Milani e Zalán)": "No control (Milani and Zalán sketch)",
    "Embasamento (esquema)": "Basement (sketch)",
    "Fora do controle dos poços": "Outside well control",
    "Grupo Paraná": "Paraná Group",
    "Poços projetados na cortina": "Wells projected on the curtain",
    "3D regional ↗": "Regional 3D ↗",
    "3D regional: relevo, poços e o bloco da Bacia do Paraná (botão Abrir seção dos poços)": "Regional 3D: relief, wells and the Paraná Basin block (Open the well section button)",
    "Com o bloco da Bacia do Paraná (camadas dos poços ANP de SC) e a seção dos poços.": "With the Paraná Basin block (layers from the ANP wells of SC) and the well section.",
})

DICT.update({
    "Animação da colocação das intrusivas (hipótese de trabalho)": "Animation of the intrusion emplacement (working hypothesis)",
})

DICT.update({
    'Bloco da bacia: camadas dos 11 poços ANP de SC projetadas numa reta (azimute 106°) e estendidas na perpendicular a ela; entre poços é interpolação linear; abaixo do fundo dos poços, só esquema (Milani e Zalán, 1998); a leste dos poços, sem controle. Discos das soleiras: raio esquemático de 15 km, não medido; espessuras menores que 40 m são desenhadas com 40 m.': "Basin block: layers of the 11 ANP wells of SC projected onto a line (azimuth 106°) and extended perpendicular to it; between wells it is linear interpolation; below the well bottoms, sketch only (Milani and Zalán, 1998); east of the wells, no control. Sill discs: schematic radius of 15 km, not measured; thicknesses under 40 m are drawn as 40 m.",
    "Soleiras dos poços": "Well sills",
    'Discos esquemáticos (raio de 15 km, extensão não medida) nas cotas das soleiras vistas nos poços; deixa o terreno translúcido. Com a seção aberta, onde os discos cruzam a cortina aparecem faixas verdes': "Schematic discs (15 km radius, extent not measured) at the depths of the sills seen in the wells; makes the terrain translucent. With the section open, green bands appear where the discs cross the curtain",
    "Soleiras dos poços (discos esquemáticos)": "Well sills (schematic discs)",
    "Soleiras na seção (discos esquemáticos)": "Sills on the section (schematic discs)",
    "Soleiras dos poços (centros)": "Well sills (centres)",
})

DICT.update({"Soleiras medidas nos poços (Serra Geral)": "Sills measured in the wells (Serra Geral)"})

DICT.update({"Fundo": "Background", "Câmera": "Camera", "Análise": "Analysis", "Outras páginas": "Other pages"})

DICT.update({"Cubos (drone)": "Cubes (drone)"})

DICT.update({"Painel": "Panel"})

DICT.update({"Aparência": "Appearance"})

# --- Cubinhos de geofisica de detalhe (zooms3d/cubos/geof_*.html) ---
DICT.update({
    "Magnetometria": "Magnetometry", "Sinal analítico": "Analytic signal", "Só relevo": "Terrain only",
    "Carregando o cubo…": "Loading the cube…",
    "Geofísica · Setor Central": "Geophysics · Central sector", "Geofísica · Setor Norte": "Geophysics · North sector", "Geofísica · Setor Sul": "Geophysics · South sector",
    "campo magnético, em nT (ver a barra)": "magnetic field, in nT (see the bar)",
    "amplitude do sinal analítico (unidade na barra)": "analytic signal amplitude (unit on the bar)",
    "Relevo do modelo 3D do projeto, em cinza, só para dar forma ao terreno.": "Terrain of the project's 3D model, in grey, only to give the ground its shape.",
    "Mapa de cores no formato de imagem (GeoTIFF RGB) com a barra de cores recebida; os valores numéricos não vieram junto. A escala é própria deste setor: não compare as cores com as de outro setor.":
        "Colour map as an image (RGB GeoTIFF) with the colour bar received; the numeric values did not come with it. The scale belongs to this sector: do not compare its colours with another sector's.",
    "O volume abaixo do relevo é só para dar forma ao bloco: não há geologia nem geofísica em profundidade.":
        "The volume below the terrain only gives the block its shape: there is no geology or geophysics at depth.",
    "Zoom 3D (Bela Vista) ↗": "Zoom 3D (Bela Vista) ↗", "Cubos (geofísica)": "Cubes (geophysics)",
    "Setor Central ↗": "Central sector ↗", "Setor Norte ↗": "North sector ↗", "Setor Sul ↗": "South sector ↗",
})
for _pt, _en in (("Central", "Central"), ("Norte", "North"), ("Sul", "South")):
    RX.append([r"^" + _pt + r" · (\d+) × (\d+) m · relevo de (\d+) a (\d+) m · grade do relevo de (\d+) m \(o relevo do modelo é mais grosseiro que os mapas de geofísica\)\. Mapas de geofísica: Laboratório de Geoquímica da UFSC; processamento a confirmar\.$",
               "", _en + " · $1 × $2 m · terrain from $3 to $4 m · terrain grid of $5 m (the model terrain is coarser than the geophysics maps). Geophysics maps: UFSC Geochemistry Laboratory; processing to be confirmed."])

# --- Panorama 3D: geofisica regional (Tilt) ---
DICT.update({
    "Geofísica regional (Tilt)": "Regional geophysics (Tilt)",
    "Geofísica regional: Tilt da magnetometria aérea (AGG) em cores do próprio mapa, sem barra de cores nem valores; cobre só parte da área (≈ 112 × 126 km); a superfície tem passo de 350 m e o mapa original ~78 m. Dados do Laboratório de Geoquímica da UFSC; processamento a confirmar. Some quando a seção dos poços está aberta.":
        "Regional geophysics: Tilt of the airborne magnetometry (AGG) in the map's own colours, with no colour bar or values; it covers only part of the area (≈ 112 × 126 km); the surface has a 350 m step and the original map ~78 m. Data from the UFSC Geochemistry Laboratory; processing to be confirmed. It disappears while the well section is open.",
})

# --- cubinhos de geofisica: projecao nas paredes ---
DICT.update({
    "Projeção nas paredes": "Projection on the walls",
    "Repete o mapa de superfície para baixo nas quatro paredes do bloco, escurecendo com a profundidade. É extrusão vertical: não é profundidade medida nem modelada.":
        "Repeats the surface map downward on the four walls of the block, darkening with depth. It is a vertical extrusion: it is neither measured nor modelled depth.",
    "Projeção nas paredes: o mapa de superfície repetido para baixo (extrusão vertical), escurecendo com a profundidade. Não há dado de profundidade: não leia isso como corpo em subsuperfície.":
        "Projection on the walls: the surface map repeated downward (vertical extrusion), darkening with depth. There is no depth data: do not read this as a body in the subsurface.",
})

# --- cubinhos de geofisica: Tilt regional onde falta o mapa local ---
DICT.update({
    "Tilt regional (fora do mapa local)": "Regional Tilt (outside the local map)",
    "Onde falta o mapa local, entra o Tilt regional (mapa aéreo de menor resolução, outra escala, sem barra de cores), mais escuro. Não compare as cores com as do mapa local.":
        "Where the local map is missing, the regional Tilt is used (lower-resolution airborne map, a different scale, no colour bar), drawn darker. Do not compare its colours with the local map.",
    "Onde falta o mapa local, entra o Tilt regional (mapa aéreo de menor resolução), desenhado mais escuro. É outro mapa, de outra escala e sem barra de cores: não compare as cores com as do mapa local. Dados do Laboratório de Geoquímica da UFSC; processamento a confirmar.":
        "Where the local map is missing, the regional Tilt (lower-resolution airborne map) is used, drawn darker. It is a different map, on a different scale and with no colour bar: do not compare its colours with the local map. Data from the UFSC Geochemistry Laboratory; processing to be confirmed.",
})

# --- Horst sozinho (Dominio sul voltou ao Zoom 3D) ---
DICT.update({
    "Horst 3D ↗": "Horst 3D ↗", "Horst 3D": "Horst 3D", "Horst — Taió": "Horst — Taió", "Horst": "Horst",
})

DICT.update({'Quatro blocos 3D de detalhe — Bela Vista, Pechincha, Domínio norte e Domínio sul — com relevo real, empilhamento sedimentar, soleiras, diques, lineamentos, pontos de campo e poços, mais os cubos geológicos sobre o relevo do drone e os cubos de geofísica. O Horst fica em página própria.': 'Four 3D detail blocks — Bela Vista, Pechincha, North domain and South domain — with real relief, sedimentary stacking, sills, dikes, lineaments, field points and wells, plus the geological cubes over the drone relief and the geophysics cubes. The Horst is on its own page.'})

DICT.update({
    "Tilt da magnetometria aérea (AGG) sobre o relevo: só imagem de cores, sem barra nem valores; cobre parte da área":
        "Tilt of the airborne magnetometry (AGG) over the terrain: colour image only, with no colour bar or values; it covers part of the area",
})

# --- cubos de detalhe do drone (Bela Vista e Setor Norte) ---
DICT.update({
    "Cubo de detalhe · Bela Vista": "Detail cube · Bela Vista",
    "Cubo de detalhe · Setor Norte (pedreira)": "Detail cube · North sector (quarry)",
    "Modelo geológico interpretado · Taió Plumbing System": "Interpreted geological model · Taió Plumbing System",
    "⚠ Interpretado. O mapa só mostra o que aflora: espessuras e mergulho do contato abaixo não foram medidos, são parâmetros de visualização.":
        "⚠ Interpreted. The map only shows what crops out: thicknesses and the contact dip below were not measured, they are display parameters.",
    "Alternância de dedos (fingers) de soleira com cobertura sedimentar; a soleira se liga ao corpo maior ao norte. O dique não foi vetorizado.":
        "Alternating sill fingers with sedimentary cover; the sill joins the larger body to the north. The dike was not digitised.",
    "Soleira a leste e sedimentar a oeste, separadas pelo contato vetorizado.": "Sill to the east and sedimentary rock to the west, separated by the digitised contact.",
    "Ressalvas do relevo do drone": "Caveats on the drone relief",
    "Na mata alta do sul as copas saem borradas e o relevo tem falhas e remendos.": "In the tall forest to the south the canopies come out blurred and the relief has gaps and patches.",
    "O 3D mostra a superfície (copas e blocos soltos), não o terreno nu.": "The 3D shows the surface (canopies and loose blocks), not the bare ground.",
    "Comparada às curvas de nível do projeto, a altitude fica em média 16 m acima e a diferença varia cerca de 4 m a cada 100 m: não use o relevo para medir mergulhos suaves.":
        "Compared with the project's contour lines, the altitude is on average 16 m higher and the difference varies by about 4 m per 100 m: do not use the relief to measure gentle dips.",
    "Mata e telhados foram removidos. Embaixo deles (48% do cubo) o relevo é estimado pelas curvas de nível de 5 m, não medido.":
        "Forest and roofs were removed. Under them (48% of the cube) the relief is estimated from the 5 m contour lines, not measured.",
    "No chão aberto vale o drone, com a altitude ajustada às curvas de nível do projeto.": "On open ground the drone data are used, with the altitude adjusted to the project's contour lines.",
    "Superfície": "Surface", "Litologia": "Lithology", "Ortofoto": "Orthophoto", "Mostrar": "Show",
    "Terreno (esconda para ver a soleira por dentro)": "Terrain (hide it to see the sill inside)",
    "Corpo da soleira (topo e base)": "Sill body (top and base)", "Paredes do cubo": "Cube walls",
    "Parâmetros interpretados": "Interpreted parameters",
    "Espessura da soleira": "Sill thickness", "Cobertura sedimentar máx.": "Max. sedimentary cover", "Mergulho do contato": "Contact dip",
    "Fundo abaixo da soleira": "Floor below the sill", "Vista": "View", "Exagero vertical": "Vertical exaggeration",
    "Vista padrão": "Default view", "Vista de cima": "Top view", "Legenda": "Legend",
    "Soleira (finger)": "Sill (finger)", "Sedimentar (cobertura e encaixante)": "Sedimentary (cover and host rock)",
})
RX.append([r"^(\d+) × (\d+) m · relevo ([\d.]+)–([\d.]+) m · cubo vai até (\d+) m \((\d+) m de profundidade\) · exagero vertical ([\d,.]+)×$", "",
           "$1 × $2 m · relief $3–$4 m · cube goes down to $5 m ($6 m deep) · vertical exaggeration $7×"])
RX.append([r"^Contato do mapa: lito_detalhe \(MyProject\.gdb\)\. Relevo: DTM do ODM \(a vegetação não foi toda removida\)\. ([\d.,]+)% do cubo é soleira aflorante\. Cobertura = menor entre a espessura máx\. e \(distância ao finger × tan do mergulho\)\.$", "",
           "Map contact: lito_detalhe (MyProject.gdb). Relief: ODM DTM (the vegetation was not all removed). $1% of the cube is outcropping sill. Cover = the smaller of the max. thickness and (distance to the finger × tan of the dip)."])
RX.append([r"^Contato do mapa: lito_detalhe \(MyProject\.gdb\)\. Relevo: drone no chão aberto \+ curvas de nível sob a mata\. ([\d.,]+)% do cubo é soleira aflorante\. Cobertura = menor entre a espessura máx\. e \(distância ao finger × tan do mergulho\)\.$", "",
           "Map contact: lito_detalhe (MyProject.gdb). Relief: drone on open ground + contour lines under the forest. $1% of the cube is outcropping sill. Cover = the smaller of the max. thickness and (distance to the finger × tan of the dip)."])
RX.append([r"^Origem \(NW\): E (\d+) · N (\d+) · (.+)\. Soleira com espessura constante; o dique ao norte não foi vetorizado\.$", "",
           "Origin (NW): E $1 · N $2 · $3. Sill of constant thickness; the dike to the north was not digitised."])

DICT.update({"8× (padrão)": "8× (default)"})

# --- Hub: identidade visual na abertura e identidade dos botoes ---
DICT.update({
    "Tempo": "Time",
    "Identidade visual ↓": "Visual identity ↓",
    "Identidade dos botões": "Button identity",
    "liga e desliga o que aparece": "switches what is shown on and off",
    "textura, mapa-base, exagero e tema": "texture, base map, exaggeration and theme",
    "vistas prontas e giro": "ready-made views and rotation",
    "cortes, seções e posição": "cuts, sections and position",
    "etapas, animação e velocidade": "stages, animation and speed",
    "painéis, legenda e exportar": "panels, legend and export",
    "leva a outra tela (contorno tracejado)": "opens another page (dashed outline)",
    "A cor do botão diz a função, não o conteúdo: preenchido = ligado; só contorno = desligado. Os mesmos grupos e cores aparecem em todas as telas, nos temas escuro e claro.":
        "The button colour tells the function, not the content: filled = on; outline only = off. The same groups and colours appear on every page, in both the dark and light themes.",
})

DICT.update({"Botões": "Buttons"})

DICT.update({
    "Modelo hipotético de colocação — Taió": "Hypothetical emplacement model — Taió",
    "Modelo hipotético de colocação": "Hypothetical emplacement model",
    "Esquema em blocos da colocação das intrusivas de Taió (Alto-Ti e Baixo-Ti) e da abertura do Atlântico Sul, resumindo os últimos ~200 milhões de anos até a posição atual.":
        "Block scheme of the emplacement of the Taió intrusives (High-Ti and Low-Ti) and of the opening of the South Atlantic, summarising the last ~200 million years up to the present position.",
    "Baixar": "Download",
    "Hipótese de trabalho.": "Working hypothesis.",
    "Esquemático, sem escala. A ordem entre os pulsos (Alto-Ti corta Baixo-Ti), a câmara do Alto-Ti mais funda que a do Baixo-Ti e os volumes relativos não têm observação de campo que os confirme.":
        "Schematic, not to scale. The order between pulses (High-Ti cuts Low-Ti), the High-Ti chamber being deeper than the Low-Ti chamber and the relative volumes have no field observation to confirm them.",
    "Quatro blocos esquemáticos: pacote sedimentar e câmaras; Baixo-Ti; Alto-Ti cortando o Baixo-Ti; erosão e situação atual, com seções da abertura do Atlântico Sul ao lado de cada bloco":
        "Four schematic blocks: sedimentary pile and chambers; Low-Ti; High-Ti cutting the Low-Ti; erosion and present-day situation, with sections of the South Atlantic opening beside each block",
    "Modelo hipotético de colocação ↗": "Hypothetical emplacement model ↗",
    "Figura esquemática em quatro blocos: pacote sedimentar e câmaras, Baixo-Ti, Alto-Ti cortando o Baixo-Ti e erosão, com a abertura do Atlântico Sul resumida nos últimos ~200 Ma. A ordem de corte é uma hipótese de trabalho.":
        "Schematic figure in four blocks: sedimentary pile and chambers, Low-Ti, High-Ti cutting the Low-Ti and erosion, with the opening of the South Atlantic summarised over the last ~200 Ma. The cutting order is a working hypothesis.",
})

DICT.update({
    "Modelo de colocação ↗": "Emplacement model ↗",
    "Bloco 3D do modelo hipotético de colocação, com a abertura do Atlântico Sul nos últimos ~200 Ma (hipótese de trabalho)":
        "3D block of the hypothetical emplacement model, with the opening of the South Atlantic over the last ~200 Ma (working hypothesis)",
})

# ---- Bela Vista · dedos de soleira (cubos\dedos_belavista.html) ----
DICT.update({
    "Bela Vista · dedos de soleira — Taió Plumbing System": "Bela Vista · sill fingers — Taió Plumbing System",
    "— dedos de soleira": "— sill fingers",
    "Bela Vista · dedos de soleira": "Bela Vista · sill fingers",
    "Ortofoto do drone": "Drone orthophoto",
    "Ortofoto com os contatos desenhados no campo: vermelho = soleira, amarelo = sedimentar": "Orthophoto with the contacts drawn in the field: red = sill, yellow = sedimentary",
    "Litologia interpretada: vermelho = soleira aflorante; bege = coberto pelo resto sedimentar": "Interpreted lithology: red = outcropping sill; beige = covered by the sedimentary remnant",
    "Ortofoto + contatos de campo": "Orthophoto + field contacts",
    "1,5× (padrão)": "1.5× (default)",
    "Terreno / solo": "Terrain / soil",
    "Terreno e solo. Desligue para ver a soleira por dentro.": "Terrain and soil. Turn off to see the sill from inside.",
    "Soleira (finger)": "Sill (finger)",
    "Corpo da soleira (o finger), entre as duas linhas do campo. Forma em profundidade presumida.": "Sill body (the finger), between the two field lines. Shape at depth is presumed.",
    "Paredes do cubo": "Cube walls",
    "Paredes e base do cubo": "Cube walls and base",
    "Atitudes": "Attitudes",
    "Atitudes medidas em campo (discos no terreno)": "Attitudes measured in the field (discs on the terrain)",
    "Rótulos": "Labels",
    "Rótulos de campo": "Field labels",
    "Por baixo": "From below",
    "Olha por baixo: mostra a base do finger": "Looks from below: shows the base of the finger",
    "Hipóteses": "Assumptions",
    "Valores presumidos (espessura, solo, camada de referência) que você pode ajustar": "Assumed values (thickness, soil, reference layer) that you can adjust",
    "Hipóteses presumidas": "Assumed parameters",
    "Interpretado: só o afloramento, os traços e as atitudes vêm do campo. A forma em profundidade, a espessura e a cobertura sedimentar são presumidas.":
        "Interpreted: only the outcrop, the traces and the attitudes come from the field. The shape at depth, the thickness and the sedimentary cover are assumed.",
    "Soleira aflorante (fácies cinzentas e pontos marcados no campo)": "Outcropping sill (grey facies and points marked in the field)",
    "Soleira sob o solo: clara = fina, escura = grossa": "Sill under the soil: light = thin, dark = thick",
    "Resto sedimentar sobre o finger (solo)": "Sedimentary remnant over the finger (soil)",
    "Sedimentar encaixante": "Host sedimentary rock",
    "Camada sedimentar de referência (plana, presumida)": "Reference sedimentary layer (flat, assumed)",
    "Atitude medida: soleira": "Measured attitude: sill",
    "sedimentar": "sedimentary",
    "Dados e ressalvas": "Data and caveats",
    "Relevo do drone": "Drone relief",
    "Espessura máx. do finger": "Max. finger thickness",
    "Afinamento nas bordas da faixa": "Thinning at the strip edges",
    "Solo onde a soleira aflora": "Soil where the sill crops out",
    "Resto sedimentar sobre o finger": "Sedimentary remnant over the finger",
    "Camada de referência": "Reference layer",
    "Opacidade do terreno": "Terrain opacity",
    "Todos os valores acima são presumidos: não foram medidos em profundidade.": "All values above are assumed: they were not measured at depth.",
    "ITC-42 · pedreira 8 m de altura, lóbulos inflados (dado de campo)": "ITC-42 · quarry 8 m high, inflated lobes (field data)",
    "ITC-43 · pedreira 9 m, topo convexo (dado de campo)": "ITC-43 · quarry 9 m, convex top (field data)",
    "Cava com lago": "Pit with lake",
    "2º morro cinza: face norte com soleira (traço de campo, posição aproximada)": "2nd grey hill: north face with sill (field trace, approximate position)",
    "Perfil O→L": "Profile W→E",
})
RX.extend([
    [r"^(\d+) × (\d+) m · relevo ([\d.]+)–([\d.]+) m · cubo com (\d+) m de profundidade · exagero vertical ([\d,]+)×$", "", "$1 × $2 m · relief $3–$4 m · cube $5 m deep · vertical exaggeration $6×"],
    [r"^Campo no recorte: (\d+) atitudes de soleira \(mergulho médio (\d+)°, (\d+)–(\d+)°\) e (\d+) de sedimentar \(mergulho médio (\d+)°\)\. ", "",
     "Field data in the crop: $1 sill attitudes (mean dip $2°, $3–$4°) and $5 sedimentary ($6° mean dip). "],
    [r"^(\d+) m$", "", "$1 m"],
])
FRAG.extend([
    ["Rumo lido pela regra da mão direita (suposta, não registrada no banco). As pedreiras de 8–9 m dão a espessura mínima observada. Os traços de campo (3D) foram registrados na ortofoto por feições comuns: posição aproximada nas paredes íngremes; o vermelho do morro cinza foi desenhado só na face norte. A soleira fica só na faixa entre as duas linhas do campo (prolongada nas pontas); fora dela o cubo é sedimentar. Dentro da faixa ela está coberta pelo resto sedimentar e só aflora nas fácies cinzentas (segmentadas da ortofoto por cor, em janelas escolhidas) e onde o campo marcou vermelho.",
     "Strike read by the right-hand rule (assumed, not recorded in the database). The 8–9 m quarries give the minimum observed thickness. The field traces (3D) were registered on the orthophoto by common features: approximate position on steep walls; the red on the grey hill was drawn only on the north face. The sill lies only in the strip between the two field lines (extended at the ends); outside it the cube is sedimentary. Inside the strip it is covered by the sedimentary remnant and crops out only in the grey facies (segmented from the orthophoto by colour, in chosen windows) and where the field marked red."],
    ["Contatos do mapa: lito_detalhe (MyProject.gdb) + traços.", "Map contacts: lito_detalhe (MyProject.gdb) + traces."],
    ["Origem (NW): ", "Origin (NW): "],
])
DICT.update({
    "Bela Vista · dedos ↗": "Bela Vista · fingers ↗",
    "Bela Vista: dedos (fingers) de soleira cobertos pelo resto sedimentar, com contatos e atitudes de campo": "Bela Vista: sill fingers covered by the sedimentary remnant, with field contacts and attitudes",
})
# ---- Setor Norte (cubos\cubo_norte.html) ----
DICT.update({
    "Setor Norte (pedreira) — cubo de detalhe — Taió Plumbing System": "North Sector (quarry) — detail cube — Taió Plumbing System",
    "— cubo geológico interpretado": "— interpreted geological cube",
    "Setor Norte (pedreira)": "North Sector (quarry)",
    "Litologia mapeada: vermelho = soleira; bege = sedimentar": "Mapped lithology: red = sill; beige = sedimentary",
    "Corpo da soleira": "Sill body",
    "Corpo da soleira (topo e base). Forma em profundidade presumida.": "Sill body (top and base). Shape at depth is assumed.",
    "Olha por baixo: mostra a base da soleira": "Looks from below: shows the base of the sill",
    "Valores presumidos (espessura, cobertura, mergulho do contato) que você pode ajustar": "Assumed values (thickness, cover, contact dip) that you can adjust",
    "Parâmetros presumidos": "Assumed parameters",
    "Interpretado: só o contato que aflora vem do mapa. Espessura da soleira, cobertura sedimentar e mergulho do contato em profundidade são presumidos.": "Interpreted: only the outcropping contact comes from the map. Sill thickness, sedimentary cover and contact dip at depth are assumed.",
    "Soleira (mapeada; em profundidade, presumida)": "Sill (mapped; at depth, assumed)",
    "Sedimentar (cobertura sobre a soleira)": "Sedimentary (cover over the sill)",
    "Sedimentar abaixo da soleira (presumido)": "Sedimentary below the sill (assumed)",
    "Espessura da soleira": "Sill thickness",
    "Cobertura sedimentar máx.": "Max. sedimentary cover",
    "Mergulho do contato": "Contact dip",
    "Fundo abaixo da soleira": "Depth below the sill",
})
FRAG.extend([
    ["Soleira a leste e sedimentar a oeste, separadas pelo contato vetorizado.", "Sill to the east and sedimentary to the west, separated by the digitized contact."],
    ["Contato do mapa: lito_detalhe (MyProject.gdb). Relevo: ", "Map contact: lito_detalhe (MyProject.gdb). Relief: "],
    ["drone no chão aberto + curvas de nível sob a mata", "drone on open ground + contour lines under the forest"],
    ["DTM do ODM (a vegetação não foi toda removida)", "ODM DTM (vegetation not fully removed)"],
    ["% do cubo é soleira aflorante. Cobertura = menor entre a espessura máx. e (distância ao contato × tan do mergulho). Soleira com espessura constante.", "% of the cube is outcropping sill. Cover = the smaller of the max. thickness and (distance to the contact × tan of the dip). Sill of constant thickness."],
])
DICT.update({"Restaurar padrão": "Restore defaults"})
