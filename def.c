// def First(miqdor:int, products:list[dict]):
//     return sorted(products, key=lambda x: x['price'], reverse=True)[:miqdor]
    

// market = [
//     {"name": "non", "price":5000},
//     {"name": "go'sht", "price":150000},
//     {"name": "yog'", "price":17000},
//     {"name": "tuxum", "price":42000},
//     {"name": "guruch", "price":12000},
//     {"name": "suv", "price":3000}
// ]

// nechta = int(input("Nechta qimmat mahsulot: "))

// natija = First(nechta, market)
// print(natija)



// def Second(a:int, b:int):
//     count = 0
//     print(a, end="->")
//     while a/2 > b:
//         count += 1
//         a = a / 2
//         print(a, end="->")
//     print(count)


// a = int(input("A: "))
// b = int(input("B: "))
// Second(a, b)



// def Third(p1:list, p2:list):
//     u1, u2 = 3, 3 
//     for index in range(len(p1)):
//         if p1[index] == "share":
//             u1 -= 1
//             u2 += 3 

//         if p2[index] == "share":
//             u2 -= 1
//             u1 += 3  

//     return [u1,u2]

// user1 = ["share", "share", "share"]
// user2 = ["steal", "share", "steal"]

// print(Third(user1, user2))
