"""Giải nén chuỗi lệnh di chuyển cho robot xếp hàng trong kho Tiki."""


def decode_v1(commands):
    """Giải nén chuỗi bằng đệ quy."""
    index = 0

    def decode(expect_close=False):
        nonlocal index
        result = ""
        while index < len(commands):
            char = commands[index]
            if char in "LURD":
                result += char
                index += 1
            elif char.isdigit():
                repeat = 0
                while index < len(commands) and commands[index].isdigit():
                    repeat = repeat * 10 + int(commands[index])
                    index += 1
                if repeat == 0 or index >= len(commands) or commands[index] != "[":
                    raise ValueError("Chuỗi lệnh không hợp lệ")
                index += 1
                inner = decode(True)
                result += inner * repeat
            elif char == "]":
                if not expect_close:
                    raise ValueError("Chuỗi lệnh không hợp lệ")
                index += 1
                return result
            else:
                raise ValueError("Chuỗi lệnh không hợp lệ")
        if expect_close:
            raise ValueError("Chuỗi lệnh không hợp lệ")
        return result
    return decode()

""" 
3[R]U 



"""

def decode_v2(commands): 
    """Cùng kết quả với decode_v1, cài theo giải pháp thứ hai."""
    stack = []
    current = ""
    repeat = None
    for char in commands:
        if char.isdigit():
            if repeat is None:
                repeat = 0
            repeat = repeat * 10 + int(char)
        elif char == "[":
            if repeat is None or repeat == 0:
                raise ValueError("Chuỗi lệnh không hợp lệ")
            stack.append((current,  repeat))
            current = ""
            repeat = None
        elif char == "]":
            if repeat is not None or len(stack) == 0:
                raise ValueError("Chuỗi lệnh không hợp lệ")
            previous, count = stack.pop()
            current = previous + current * count
        elif char in "LRUD":
            if repeat is not None:
                raise ValueError("Chuỗi lệnh không hợp lệ")
            current += char
        else:
            raise ValueError("Chuỗi lệnh không hợp lệ")
    if repeat is not None or len(stack) > 0:
        raise ValueError("Chuỗi lệnh không hợp lệ")
    return current


def route_message(commands):
    """Thông báo cho bảng điều khiển robot, dùng giải pháp đã chọn."""
    try:
        result = decode_v2(commands)

        if len(result) > 12:
            return(f"{len(result)} bước: {result[:12]}...")
        else:
            return(f"{len(result)} bước: {result}")

    except ValueError:
        return("Từ chối: Chuỗi lệnh không hợp lệ")

if __name__ == "__main__":
    for cmd in ("3[R]U", "2[L3[R]]D", "10[U]", "R2[]L", "3[R", "2]R", "0[R]", "2[x]"):
        print(f"{cmd!r:12} -> {route_message(cmd)}")
    print("Lồng 3.000 tầng:", route_message("1[" * 3000 + "R" + "]" * 3000))
