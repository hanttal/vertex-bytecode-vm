import compiler
import vm

source = """
x = 10;
if (x > 5) {
    print(1)
} else {
    print(0)
};
i = 1;
while (i <= 3) {
    print(i);
    i = i + 1
}
"""
try:
    vm.run_vm(compiler.compile_source("print(10 / 0)"))
except ZeroDivisionError:
    print("Division by zero test passed")

result = vm.run_vm(compiler.compile_source("x = 10; y = 5; z = x + y"))

assert result["z"] == 15

print("Variable test passed")

print("Testing negative numbers:")
vm.run_vm(compiler.compile_source("print(-5)"))

print("Testing boolean values:")
vm.run_vm(compiler.compile_source("print(true); print(false)"))

print("Testing strings:")
vm.run_vm(compiler.compile_source('print("Hello Vertex")'))

print("Testing boolean conditions:")
vm.run_vm(compiler.compile_source(
    "if (true) { print(100) } else { print(200) }"
))

#Test nested loops and conditions
print("Testing nested loops and conditions:")

source = """
i = 1;
while (i <= 5) {
    if (i > 3) {
        print(i)
    };
    i = i + 1
}
"""
#testing unsupported features
try:
    compiler.compile_source("x = [1, 2, 3]")
except ValueError:
    print("Unsupported feature test passed")
else:
    raise AssertionError("Unsupported feature test failed")
vm.run_vm(compiler.compile_source(source))