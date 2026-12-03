// Same function as deploy/api/geo.js. Vercel reads api/ from the project's root directory: this copy is used
// when that is the repository root, the one in deploy/ when it is deploy/. Keep the two files identical.
module.exports = require('../deploy/api/geo.js');
