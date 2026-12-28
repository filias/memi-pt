"""What each category is, for its landing page, side panel and search snippet.

Read by MemiConfig(category_descriptions=...), DESCRIPTIONS in Portuguese and
DESCRIPTIONS_EN for the English game at /en/. Each says what the card shows
and what to answer, with a few of the names people search for; {count} is the
category's size, kept current by the engine. Under ~160 characters, so the
search snippet shows it whole.
"""

DESCRIPTIONS = {
    # -- Cultura --
    "cultura:clubes": "Os emblemas dos {count} clubes da Primeira Liga: diz de que clube é cada um, do Benfica, do Porto e do Sporting ao Braga e ao Rio Ave.",
    "cultura:comida": "Adivinha {count} pratos, doces e bebidas de Portugal pela fotografia, do pastel de nata e da francesinha ao bacalhau à Brás e ao caldo verde.",
    "cultura:monumentos": "Adivinha {count} monumentos de Portugal pela fotografia, da Torre de Belém e do Mosteiro dos Jerónimos ao Palácio da Pena e à Torre dos Clérigos.",
    "cultura:pinturas": "Diz o título de {count} quadros de pintores portugueses, dos Painéis de São Vicente ao Grupo do Leão, ao Fado e ao Retrato de Fernando Pessoa.",
    # -- Geografia --
    "geografia:cidades": "Adivinha {count} cidades e vilas de Portugal pela fotografia, de Lisboa, do Porto e de Coimbra a Óbidos, Sintra e Angra do Heroísmo.",
    "geografia:distritos": "Os {count} distritos e regiões autónomas de Portugal: o mapa mostra onde fica, tu dizes qual é, de Viana do Castelo a Faro, dos Açores à Madeira.",
    "geografia:rios": "Adivinha {count} rios de Portugal pelo mapa do seu curso, do Tejo, do Douro e do Guadiana ao Mondego e ao Zêzere.",
    # -- Língua --
    "língua:inglês → português": "Lê a frase em inglês e responde em português europeu: {count} palavras e expressões do dia a dia, de «hello» e «thank you» a «the bill, please».",
    "língua:português → inglês": "Lê e ouve a frase em português e diz o que significa em inglês: {count} palavras e expressões, de «olá» e «obrigado» a «saúde!» e «não percebo».",
    # -- Natureza --
    "natureza:animais": "Adivinha {count} animais de Portugal, da terra e do mar, pela fotografia: do lince-ibérico e da cegonha-branca ao golfinho-roaz, à poupa e ao polvo.",
    "natureza:plantas": "Adivinha {count} árvores, arbustos e flores de Portugal pela fotografia, do sobreiro e da oliveira ao medronheiro, ao rosmaninho e à hortênsia.",
    # -- Pessoas --
    "pessoas:antes de 1143": "Quem é? Reconhece {count} figuras de antes da fundação do reino, em 1143, de Viriato e Sertório ao Conde D. Henrique, D. Teresa e Egas Moniz.",
    "pessoas:monarquia 1143-1910": "Quem é? Reconhece {count} figuras da monarquia: reis, rainhas, navegadores, escritores e artistas, de D. Afonso Henriques e Vasco da Gama a Camões.",
    "pessoas:república 1910-presente": "Quem é? Reconhece {count} figuras da República: políticos, escritores, músicos, artistas e desportistas, de Mário Soares a Fernando Pessoa, Amália e Eusébio.",
}

DESCRIPTIONS_EN = {
    # -- Culture --
    "cultura:clubes": "The crests of the {count} Primeira Liga clubs: name each one, from Benfica, Porto and Sporting to Braga and Rio Ave.",
    "cultura:comida": "Name {count} Portuguese dishes, sweets and drinks from a photo, from pastel de nata and francesinha to bacalhau à Brás and port wine.",
    "cultura:monumentos": "Name {count} monuments of Portugal from a photo, from Belém Tower and the Jerónimos Monastery to Pena Palace and the Clérigos Tower.",
    "cultura:pinturas": "Name {count} paintings by Portuguese artists, from the Saint Vincent Panels to The Lion Group, Fado and the Portrait of Fernando Pessoa.",
    # -- Geography --
    "geografia:cidades": "Name {count} Portuguese cities, towns and villages from a photo, from Lisbon, Porto and Coimbra to Óbidos, Sintra and Angra do Heroísmo.",
    "geografia:distritos": "Portugal's {count} districts and autonomous regions: the map shows where, you name which, from Viana do Castelo to Faro, the Azores and Madeira.",
    "geografia:rios": "Name {count} Portuguese rivers from a map of their course, from the Tagus, Douro and Guadiana to the Mondego and Zêzere.",
    # -- Language --
    "língua:inglês → português": "Read the English and say it in European Portuguese: {count} everyday words and phrases, from “hello” and “thank you” to “the bill, please”.",
    "língua:português → inglês": "Read and hear the Portuguese, then say it in English: {count} everyday words and phrases, from “olá” and “obrigado” to “saúde!” and “não percebo”.",
    # -- Nature --
    "natureza:animais": "Name {count} animals of Portugal, on land and at sea, from a photo: from the Iberian lynx and white stork to the bottlenose dolphin, hoopoe and octopus.",
    "natureza:plantas": "Name {count} Portuguese trees, shrubs and flowers from a photo, from the cork oak and olive tree to the strawberry tree and Spanish lavender.",
    # -- People --
    "pessoas:antes de 1143": "Who is it? Recognise {count} figures from before Portugal became a kingdom in 1143, from Viriathus and Sertorius to Count Henry and Theresa of León.",
    "pessoas:monarquia 1143-1910": "Who is it? Recognise {count} figures of the monarchy: kings, queens, navigators, writers and artists, from Afonso I and Vasco da Gama to Camões.",
    "pessoas:república 1910-presente": "Who is it? Recognise {count} figures of the Republic: politicians, writers, musicians and athletes, from Mário Soares to Fernando Pessoa, Amália and Eusébio.",
}
