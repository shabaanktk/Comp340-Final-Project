# COMP 340 HW
# Shabaan Saleem

class treeNode:
    def __init__(self, type, value, precedence):
        self.type = type
        self.value = value
        self.precedence = precedence
        self.parent = None
        self.lChild = None
        self.rChild = None

def getPrecedence(type):
    precedence = 0
    if type == "PLUS" or type == "MINUS":
        precedence = 1
    elif type == "MULTIPLICATION" or type == "DIVISION":
        precedence = 2
    return precedence

def createTreeNodeList(tokSeq):
    treeNodeList = []
    for tok in tokSeq:
        newNode = treeNode(tok.type, tok.value, getPrecedence(tok.type))
        treeNodeList.append(newNode)
    return treeNodeList

def parsing(treeNodeList):
    dummyNode = treeNode("DUMMY", "", 0)
    treeNodeList.insert(0, dummyNode)
    treeNodeList.append(dummyNode)

    for index in range(len(treeNodeList)):
        node = treeNodeList[index]

        if node.precedence == 0 and node.type != "DUMMY":
            lOp = treeNodeList[index - 1]
            rOp = treeNodeList[index + 1]

            if rOp.precedence > lOp.precedence:
                rOp.lChild = node
                node.parent = rOp

                if lOp.type != "DUMMY":
                    lOp.rChild = rOp
                    rOp.parent = lOp
            else:
                lOp.rChild = node
                node.parent = lOp

                if rOp.type != "DUMMY":
                    while lOp.parent != None:
                        if lOp.parent.precedence < rOp.precedence:
                            break
                        lOp = lOp.parent

                    if lOp.parent != None:
                        lOp.parent.rChild = rOp
                        rOp.parent = lOp.parent

                    rOp.lChild = lOp
                    lOp.parent = rOp

def findRoot(treeNodeList):
    rootNode = None
    for node in treeNodeList:
        if node.parent == None and node.type != "DUMMY":
            rootNode = node
            break
    return rootNode

def hasOuterParentheses(tokSeq):
    if len(tokSeq) < 2:
        return False

    if tokSeq[0].type != "LPAREN" or tokSeq[-1].type != "RPAREN":
        return False

    count = 0
    for i in range(len(tokSeq)):
        if tokSeq[i].type == "LPAREN":
            count += 1
        elif tokSeq[i].type == "RPAREN":
            count -= 1

        if count == 0 and i != len(tokSeq) - 1:
            return False

    return True

def splitTopLevel(tokSeq):
    pieces = []
    current = []
    depth = 0

    for tok in tokSeq:
        if tok.type == "LPAREN":
            depth += 1
            current.append(tok)
        elif tok.type == "RPAREN":
            depth -= 1
            current.append(tok)
        elif depth == 0:
            current.append(tok)
        else:
            current.append(tok)

    return current

def parse(tokSeq):
    while hasOuterParentheses(tokSeq):
        tokSeq = tokSeq[1:-1]

    if len(tokSeq) == 1 and tokSeq[0].type == "NUMBER":
        return treeNode(tokSeq[0].type, tokSeq[0].value, 0)

    if len(tokSeq) > 0 and tokSeq[0].type == "MINUS":
        minusNode = treeNode("MINUS", "-", 1)
        zeroNode = treeNode("NUMBER", "0", 0)
        rightNode = parse(tokSeq[1:])

        minusNode.lChild = zeroNode
        minusNode.rChild = rightNode
        zeroNode.parent = minusNode
        rightNode.parent = minusNode
        return minusNode

    simpleList = []
    index = 0

    while index < len(tokSeq):
        tok = tokSeq[index]

        if tok.type == "LPAREN":
            count = 1
            endIndex = index + 1

            while endIndex < len(tokSeq):
                if tokSeq[endIndex].type == "LPAREN":
                    count += 1
                elif tokSeq[endIndex].type == "RPAREN":
                    count -= 1

                if count == 0:
                    break
                endIndex += 1

            groupRoot = parse(tokSeq[index + 1:endIndex])
            groupRoot.precedence = 0
            groupRoot.parent = None
            simpleList.append(groupRoot)
            index = endIndex + 1

        else:
            simpleList.append(tok)
            index += 1

    treeNodeList = []
    for item in simpleList:
        if isinstance(item, treeNode):
            treeNodeList.append(item)
        else:
            treeNodeList.append(treeNode(item.type, item.value, getPrecedence(item.type)))

    parsing(treeNodeList)
    rootNode = findRoot(treeNodeList)
    return rootNode

def printTree(rootNode):
    if rootNode == None:
        return

    if rootNode.lChild == None and rootNode.rChild == None:
        print(rootNode.value, end="")
    else:
        print("(", end="")
        printTree(rootNode.lChild)
        print(rootNode.value, end="")
        printTree(rootNode.rChild)
        print(")", end="")