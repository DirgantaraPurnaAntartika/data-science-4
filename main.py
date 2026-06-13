"""Pertemuan 04 - Statistika dasar dan analisis data."""

import pandas as pd


IDENTITAS = {
    "Nama": "Dirgantara Purna Antartika",
    "NIM": "240401010001",
    "Kelas": "IF405",
    "Program Studi": "S1 Informatika",
}


def tampilkan_identitas():
    print("Identitas Mahasiswa")
    for label, nilai in IDENTITAS.items():
        print(f"{label}: {nilai}")
    print()


def main():
    tampilkan_identitas()

    df = pd.DataFrame(
        {
            "kelas": ["IF401", "IF401", "IF403", "IF403", "IF405", "IF405"],
            "jam_belajar": [2, 3, 4, 5, 1, 6],
            "nilai": [70, 78, 85, 88, 60, 95],
        }
    )

    print("Data:")
    print(df)

    print("\nUkuran pemusatan dan penyebaran:")
    print(df["nilai"].agg(["mean", "median", "min", "max", "std", "var"]))

    print("\nAnalisis per kelas:")
    print(df.groupby("kelas")["nilai"].agg(["count", "mean", "min", "max"]))

    print("\nKorelasi:")
    print(df[["jam_belajar", "nilai"]].corr())


if __name__ == "__main__":
    main()
