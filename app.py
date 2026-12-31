from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "#include <stdio.h>

int main()
{
    printf("Hello, World!\n");

    return 0;
}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=6000)
