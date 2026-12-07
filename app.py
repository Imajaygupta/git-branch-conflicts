
const http = require("http");

const PORT = 9000;

const server = http.createServer((req, res) => {
    res.writeHead(200, {
        "Content-Type": "application/json"
    });

    const response = {
        message: "Hello from Node.js!",
        application: "AWS EC2 Live Demo",
        status: "Running successfully"
    };

    res.end(JSON.stringify(response, null, 2));
});

server.listen(PORT, "0.0.0.0", () => {
    console.log(`Server running on port ${PORT}`);
});
