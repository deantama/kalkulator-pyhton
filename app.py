from db_config import get_connection

conn = get_connection()
cursor = conn.cursor()

print("===KALKULATOR SEDERHANA===")

angka1 = float(input("Masukkan angka pertama: "))
operator = input("Masukkan operator(+, -, *, /): ")
angka2 = float(input("Masukkan angka kedua: "))

if operator == "+":
    hasil = angka1 + angka2
elif operator == "-":
    hasil = angka1 - angka2
elif operator == "*":
    hasil = angka1 * angka2
elif operator == "/":
    hasil = angka1 / angka2
else:
    print("Operator tidak valid")
    exit()

print("Hasil: ", hasil)

sql = "INSERT INTO riwayat (angka1, operator, angka2, hasil) VALUES (%s, %s, %s, %s)"
val = (angka1, operator, angka2, hasil)

cursor.execute(sql, val)
conn.commit()

print("Data berhasil disimpan ke database")

cursor.close()
conn.close()