import argparse
import art

#cli

parser = argparse.ArgumentParser()
parser.add_argument("part", type=float,
                    help='first number')
parser.add_argument("base", type=float,
                    help='second number')
args = parser.parse_args()

#calculate

def calculate(part,base):
    if base > 0:
        result = part * 100 / base
        return result
    else:
        return None

#output

def output_result(part,base,result):
    if part == int(part):
        part = int(part)
    if base == int(base):
        base = int(base)

    print(f" ● {result} %")
    print(f" ◉ Part | {part}")
    print(f" ◉ Base | {base}")
    print()

def output(part,base,result):
    if result:
        art.percent_asciiart()
        output_result(part,base,result)

    else:
        art.percent_asciiart()
        art.error_asciiart()

#run

result = calculate(args.part,args.base)
output(args.part,args.base,result)
