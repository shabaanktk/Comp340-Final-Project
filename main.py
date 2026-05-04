# COMP 340 HW
# Shabaan Saleem

import lexer
import parserr
import evaluator
import decipher

#PART 1 (LEXER TEST)
# srcCode = "((12+3*5)+5/4)"
# tokSeq = lexer.tokenize(srcCode)

# for item in tokSeq:
#     print(item.type, item.value)

#PART 2 (PARSER TEST)
# srcCode = "(1 + 2) * 5 + 4" #you can change this to test different expressions
# tokSeq = lexer.tokenize(srcCode)
# rootNode = parserr.parse(tokSeq)
# parserr.printTree(rootNode)
# print()

#PART 3 (EVALUATOR TEST)
while True:
    babyExp = input(">>> ")
    if babyExp == "poopoo":
        break

    srcCode = decipher.decipher(babyExp)
    print("Interpreted as:", srcCode)

    tokSeq = lexer.tokenize(srcCode)
    rootNode = parserr.parse(tokSeq)
    result = evaluator.evaluate(rootNode)

    print("The result is:", result)

print("Now it is time to go poo poo.")