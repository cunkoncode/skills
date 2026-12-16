const users = [];
module.exports = {
  users: { list: async ({ status }) => users.filter((u) => !status || u.status === status) },
};
