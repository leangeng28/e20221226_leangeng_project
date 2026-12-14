const express = require('express');
const app = express();
const port = 3000;

app.get('/', (req, res) => {
  res.send('My name is Theng Leang Eng ID: e20221226');
});

app.listen(port, () => {
  console.log(`Server is running on http://localhost:${port}`);
});   