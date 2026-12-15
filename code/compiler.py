import tokenizer
import parser


bytecode =[]
def compile_expression(ast):
    tag = ast["tag"]

    if tag in ("number", "string", "boolean"):
        bytecode.append(("PUSH", ast["value"]))

    elif tag =="+":
        compile_expression(ast["left"])
        compile_expression(ast["right"])
        bytecode.append(("add",None)) 

    elif tag =="-":
        compile_expression(ast["left"])
        compile_expression(ast["right"])
        bytecode.append(("sub",None))

    elif tag =="*":
        compile_expression(ast["left"])
        compile_expression(ast["right"])
        bytecode.append(("mul",None))

    
    elif tag =="/":
        compile_expression(ast["left"])
        compile_expression(ast["right"])
        bytecode.append(("div",None))

    elif tag == "unary-":
        compile_expression(ast["operand"])
        bytecode.append(("neg", None))

    elif tag == "identifier":
        bytecode.append(("load",ast["value"]))

    elif tag =="assign":

        if ast["target"]["tag"] != "identifier":
            raise ValueError("Invalid assignment target: " + ast["target"]["tag"]) #we only allow assignment to identifiers, not to other expressions
        compile_expression(ast["expression"])
        bytecode.append(("store",ast["target"]["value"]))

    elif tag in ("==","!=", "<", ">", "<=",">="):
            compile_expression(ast["left"])
            compile_expression(ast["right"])
            bytecode.append(("compare", tag))

    else:
        raise ValueError("Unsupported expression: " + tag)

def compile_statements(ast):
    tag=ast["tag"]

    if tag == "program":   #to access the full programm
        compile_statements(ast["statements"])

    elif tag == "statement_list":
        for statement in ast["statements"]:
            compile_statements(statement)

    elif tag == "print":
        compile_expression(ast["expression"])
        bytecode.append(("print",None))


    elif tag == "if":
        compile_expression(ast["condition"])

        false_jump = len(bytecode)
        bytecode.append(("jump_if_false", None))  #placeholder for the jump address

        compile_statements(ast["then"])

        if ast["else"] is not None:
            end_jump = len(bytecode)
            bytecode.append(("jump", None))  #placeholder for the jump address

            bytecode[false_jump] = ("jump_if_false", len(bytecode))  #updates the false jump address
            compile_statements(ast["else"])
            bytecode[end_jump] = ("jump", len(bytecode))  #updates the end jump address

        else:
            bytecode[false_jump] = ("jump_if_false", len(bytecode))  #updates the false jump address

    elif tag == "while":
        loop_start = len(bytecode)
        compile_expression(ast["condition"])

        exit_jump = len(bytecode)
        bytecode.append(("jump_if_false", None))  #placeholder for the jump address

        compile_statements(ast["body"])
        bytecode.append(("jump", loop_start))  #Jump back to the start of the loop
        bytecode[exit_jump] = ("jump_if_false", len(bytecode))  # Update the exit jump address
    else:
        compile_expression(ast)
        bytecode.append(("pop",None))  #to remove the result of the expression from the stack

def compile_source(source):
    bytecode.clear()  # Clear previous bytecode
    tokens = tokenizer.tokenize(source)
    ast = parser.parse(tokens)
    compile_statements(ast)

    bytecode.append(("halt", None))  #to add halt instruction at the end
    return bytecode.copy()  # it returns a copy of the bytecode to avoid external modifications
