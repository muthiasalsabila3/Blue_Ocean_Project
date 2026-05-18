import random


# =====================================
# DATA SIMULASI STABIL
# =====================================
def get_weather_data(village_id):

    # supaya lokasi yang sama
    # menghasilkan cuaca yang sama
    random.seed(
        int(village_id)
    )


    weather_list = [

        "Cerah",
        "Berawan",
        "Hujan Ringan",
        "Hujan Sedang",
        "Mendung"
    ]


    return {

        "source":
            "Blue Ocean Simulation",

        "wind":
            round(
                random.uniform(
                    5,
                    25
                ),
                1
            ),

        "wave":
            round(
                random.uniform(
                    0.5,
                    3
                ),
                1
            ),

        "rain":
            round(
                random.uniform(
                    50,
                    95
                ),
                1
            ),

        "temperature":
            round(
                random.uniform(
                    25,
                    32
                ),
                1
            ),

        "description":
            random.choice(
                weather_list
            )
    }