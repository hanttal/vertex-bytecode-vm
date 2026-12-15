import sys
import compiler
import vm

with open(sys.argv[1], "r") as file:
    source = file.read()

instructions = compiler.compile_source(source)
vm.run_vm(instructions)