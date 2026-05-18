import sqlite3
import requests
import time


db = sqlite3.connect("wilayah_indonesia.db")
cursor = db.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS provinsi(
    id TEXT PRIMARY KEY,
    nama TEXT
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS kabupaten(
    id TEXT PRIMARY KEY,
    provinsi_id TEXT,
    nama TEXT
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS desa(
    id TEXT PRIMARY KEY,
    kabupaten_id TEXT,
    nama TEXT
)
""")


# =========================
# SAFE REQUEST
# =========================
def get_json(url):

    for i in range(5):

        try:

            response = requests.get(
                url,
                timeout=20
            )

            if response.status_code == 200:

                return response.json()

        except:
            pass

        print("Retry...")
        time.sleep(2)

    return []



print("Mengambil provinsi...")


provinces = get_json(
    "https://www.emsifa.com/api-wilayah-indonesia/api/provinces.json"
)


for p in provinces:

    cursor.execute(
        "INSERT OR REPLACE INTO provinsi VALUES (?,?)",
        (
            p["id"],
            p["name"]
        )
    )


for p in provinces:

    print("Loading:", p["name"])


    regencies = get_json(
        f"https://www.emsifa.com/api-wilayah-indonesia/api/regencies/{p['id']}.json"
    )


    for r in regencies:

        cursor.execute(
            "INSERT OR REPLACE INTO kabupaten VALUES (?,?,?)",
            (
                r["id"],
                p["id"],
                r["name"]
            )
        )


        districts = get_json(
            f"https://www.emsifa.com/api-wilayah-indonesia/api/districts/{r['id']}.json"
        )


        for d in districts:

            villages = get_json(
                f"https://www.emsifa.com/api-wilayah-indonesia/api/villages/{d['id']}.json"
            )


            for v in villages:

                cursor.execute(
                    "INSERT OR REPLACE INTO desa VALUES (?,?,?)",
                    (
                        v["id"],
                        r["id"],
                        v["name"]
                    )
                )


        db.commit()


print("Database wilayah selesai.")
db.close()