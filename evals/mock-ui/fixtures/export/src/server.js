const express = require("express");
const { requireUser } = require("./auth");
const users = require("./routes/users");

const app = express();
app.use(express.json());
app.use(requireUser);
app.use("/admin/users", users);
module.exports = app;
if (require.main === module) app.listen(3000);
