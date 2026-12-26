code = int(input("Enter code(200, 300|302, 404, 500-600): "))
def describe(code):
    #code = input("Enter code(200, 300|302, 404, 500-600): ")
    match code:
        case 200:
            print("OK")
        case 300 | 302:
            return "Redirect"
        case 404:
            return "Not found"
        case c if 500 <= c <= 600:
            return "Server Error"
        case _:
            return "unknown"

print(describe(code))