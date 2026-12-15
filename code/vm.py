def run_vm(bytecode):
    stack =[]
    variables = {}
    pc = 0  #program counter

    while pc < len(bytecode):
        opcode, operand = bytecode[pc]
#Basic instructions
        if opcode == "PUSH":
            stack.append(operand)

        elif opcode == "load":
            stack.append(variables[operand])  #load the variable value onto the stack, default to 0 if not found

        elif opcode == "store":
            variables[operand] = stack[-1]  #store the top of the stack in the variable

        elif opcode == "pop":
            stack.pop()  #remove the top of the stack


#Arithmetic operations
        elif opcode =="add":
            right = stack.pop()
            left = stack.pop()
            stack.append(left + right)

        elif opcode == "sub":
            right =stack.pop()
            left = stack.pop()
            stack.append(left - right)

        elif opcode == "mul":
            right = stack.pop()
            left = stack.pop()
            stack.append(left * right)

        elif opcode == "div":
            right = stack.pop()
            left = stack.pop()
            stack.append(left / right)

        elif opcode == "neg":
            value = stack.pop()

            if type(value) is bool:
               raise TypeError("Invalid operand for unary minus")

            stack.append(-value)
#comparison operations
        elif opcode == "compare":
            right = stack.pop()
            left = stack.pop()
            if operand == "==":
                stack.append(left == right)
            elif operand == "!=":
                stack.append(left != right)
            elif operand == "<":
                stack.append(left < right)
            elif operand == ">":
                stack.append(left > right)
            elif operand == "<=":
                stack.append(left <= right)
            elif operand == ">=":
                stack.append(left >= right)

#jump print and halt

        elif opcode =="jump":
            pc = operand
            continue  #skip the pc increment

        elif opcode == "jump_if_false":
            condition =stack.pop()

            if type(condition) != bool:
                raise ValueError("Condition must be the boolean value")

            if condition == False:
                pc = operand
                continue  #skip the pc increment

        elif opcode == "print":
            value =stack.pop()

            if type(value) is bool:
                print(str(value).lower())  #print boolean values as lowercase strings
            else:
                print(value)  #print other values as they are    

        elif opcode == "halt":
            break  #exit the loop and halt the VM

        else:
            raise TypeError("Unknown opcode: " + opcode)

        pc += 1  #increment the program counter to move to the next instruction
    if len(stack) != 0:
     raise ValueError("Stack is not empty after execution")


    return variables  #return the final state of the variables after execution