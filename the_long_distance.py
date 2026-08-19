meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "ROFL":"una respuesta a una broma" ,
            "Icástico": "Natural, sin disfraz ni adorno" ,
            "Harusame": "(春雨) en japonés significa literalmente “lluvia de primavera”. Es una palabra poética usada en literatura y poesía para evocar frescura y renovación." , 

            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
   print(meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("le buscas mijo facilito")
