import requests

def ambil_data_kurs():
    url = "https://api.exchangerate-api.com/v4/latest/idr"
    data = requests.get(url)
    return data.json()["rates"]

def kurs_to_idr(mata_uang):
    return 1/nilai_tukar[mata_uang]

nilai_tukar = ambil_data_kurs()
nilai_tukar_USD = kurs_to_idr("USD")
nilai_tukar_MYR = kurs_to_idr("MYR")
print(f"1 USD = {nilai_tukar_USD: .2f}")
print(f"1 MYR = {nilai_tukar_MYR: .2f}")