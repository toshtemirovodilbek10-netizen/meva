def format_date(date_str: str) -> str:
    oylar = {
        1: "Yanvar", 2: "Fevral", 3: "Mart", 4: "Aprel",
        5: "May", 6: "Iyun", 7: "Iyul", 8: "Avgust",
        9: "Sentabr", 10: "Oktabr", 11: "Noyabr", 12: "Dekabr",
    }
    kun, oy, yil = date_str.split(".")
    return f"{int(kun)} {oylar[int(oy)]} {yil} yil"

print(format_date("13.02.2025"))  
print(format_date("01.01.2000"))   
print(format_date("30.12.2024"))   
print(format_date("15.03.1995"))   
print(format_date("09.07.2010"))    