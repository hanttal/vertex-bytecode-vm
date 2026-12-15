import compiler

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
instructions = compiler.compile_source(source)

for instruction in instructions:
    print(instruction)