"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_thai(self, number: int) -> str:
        if number < 0:
            return "number can not less than 0"
        
        if number == 0:
            return "Zero"
        
        charNum = ["ศูนย์", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
        thpos = ["","สิบ","ร้อย","พัน","หมื่น","แสน","ล้าน"]

        text = ""
        digits = str(number)
        lenght = len(digits)

        for i in range(lenght):
            digit = int(digits[i])
            pos = lenght - i - 1

            if digit == 0:
                continue

            if pos == 0:
                if digit == 1 and lenght > 1:
                    text += "เอ็ด"
                else:
                    text += charNum[digit]

            elif pos == 1:
                if digit == 1:
                    text += "สิบ"
                elif digit == 2:
                    text += "ยี่สิบ"
                else:
                    text += charNum[digit] + "สิบ"

            else:
                 text += charNum[digit] + thpos[pos]

        return text
    
#test
s = Solution()

tests = [
    -1,
    0,
    1,
    9,
    10,
    11,
    20,
    21,
    99,
    100,
    101,
    110,
    111,
    121,
    1000,
    1001,
    1010,
    1100,
    1111,
    999999,
]

for n in tests:
    print(f"{n} -> {s.number_to_thai(n)}")