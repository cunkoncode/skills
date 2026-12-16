const express = require("express");
const invoices = require("./routes/invoices");
const charges = require("./routes/charges");

const app = express();
app.use(express.json());
app.use("/v1/invoices", invoices);
app.use("/v1/charges", charges);

app.listen(process.env.PORT || 8081, () => console.log("billing up"));
