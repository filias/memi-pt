"""Where a card's picture comes from when its English article has none.

The categories look their cards up on English Wikipedia. Some have no
English article (Torre dos Clérigos), or its picture isn't free (Zeca
Afonso), so the card was never drawn. These name an article, checked by
eye, whose lead picture shows the card: mostly Portuguese Wikipedia's.
"""

# card: (Wikipedia language, article)
PICTURES = {
    # Comida
    "Sardinha assada": ("pt", "Sardinha assada"),
    "Travesseiro de Sintra": ("pt", "Travesseiro de Sintra"),
    "Ovos moles de Aveiro": ("pt", "Ovos moles de Aveiro"),
    "Leitão da Bairrada": ("pt", "Leitão assado à Bairrada"),
    "Feijoada à transmontana": ("pt", "Feijoada à transmontana"),
    "Arroz de cabidela": ("pt", "Cabidela"),
    "Croquetes": ("pt", "Croquete"),
    "Pataniscas de bacalhau": ("pt", "Pataniscas de bacalhau"),
    "Caracóis": ("pt", "Caracol"),
    "Moelas": ("pt", "Moela"),
    "Leite-creme": ("pt", "Crème brûlée"),
    "Queijada de Sintra": ("pt", "Queijada de Sintra"),
    "Açorda alentejana": ("pt", "Açorda à alentejana"),
    "Migas à alentejana": ("pt", "Migas à alentejana"),
    # Monumentos
    "Torre dos Clérigos": ("pt", "Igreja e Torre dos Clérigos"),
    "Templo Romano de Évora": ("pt", "Templo romano de Évora"),
    "Panteão Nacional": ("pt", "Panteão Nacional"),
    "Forte da Graça": ("pt", "Forte de Nossa Senhora da Graça"),
    "Praça do Comércio": ("pt", "Praça do Comércio"),
    "Castelo de Marvão": ("pt", "Castelo de Marvão"),
    "Igreja de São Roque": ("pt", "Igreja de São Roque (Lisboa)"),
    "Castelo de Sortelha": ("pt", "Castelo de Sortelha"),
    "Convento de São Francisco de Évora": ("pt", "Convento e Igreja de São Francisco (Évora)"),
    "Convento da Arrábida": ("pt", "Convento de Nossa Senhora da Arrábida"),
    "Palácio dos Marqueses de Fronteira": ("pt", "Palácio dos Marqueses de Fronteira"),
    "Palácio de Estói": ("pt", "Palácio de Estoi"),
    "Palácio do Buçaco": ("pt", "Palácio Hotel do Buçaco"),
    "MAAT": ("pt", "Museu de Arte, Arquitetura e Tecnologia"),
    "Aldeia Histórica de Piódão": ("pt", "Piódão"),
    "Castro de Monte Mozinho": ("pt", "Castro de Monte Mozinho"),
    "Forte de Peniche": ("pt", "Praça-forte de Peniche"),
    # Cidades e vilas
    "Sortelha": ("pt", "Sortelha"),
    "Piódão": ("pt", "Piódão"),
    "Costa Nova": ("pt", "Costa Nova do Prado"),
    "Pinhão": ("pt", "Pinhão (Alijó)"),
    # Natureza
    "Amêijoa": ("pt", "Amêijoa"),
    "Lagartixa": ("en", "Podarcis hispanicus"),
    "Salamandra-lusitânica": ("pt", "Salamandra-lusitânica"),
    "Urze": ("pt", "Urze"),
    # Pessoas
    "D. Isabel de Castela (mulher de D. Manuel I)": (
        "en", "Isabella of Aragon, Queen of Portugal"
    ),
    "D. Maria Ana de Áustria": ("pt", "Maria Ana da Áustria (1683–1754)"),
    "Conde de Castelo Melhor": (
        "pt", "Luís de Vasconcelos e Sousa, 3.º Conde de Castelo Melhor"
    ),
    "Gil Vicente": ("pt", "Gil Vicente"),
    "António Ferreira": ("pt", "António Ferreira"),
    "Sophia de Mello Breyner Andresen": ("pt", "Sophia de Mello Breyner Andresen"),
    "Carlos Paredes": ("pt", "Carlos Paredes"),
    "Zeca Afonso": ("pt", "José Afonso"),
    "Abel Salazar": ("pt", "Abel Salazar"),
}
