// Cifra un conteo en conteos/<archivo>.txt e imprime el enlace corto que lo abre.
// Uso: node herramientas/enlace_corto.js conteo.json archivo
const fs = require('fs'), path = require('path'), {randomBytes, createCipheriv} = require('crypto');
const [,, origen, archivo] = process.argv;
const llave = randomBytes(16), iv = randomBytes(12), c = createCipheriv('aes-128-gcm', llave, iv);
const datos = Buffer.concat([iv, c.update(JSON.stringify(JSON.parse(fs.readFileSync(origen, 'utf8')))), c.final(), c.getAuthTag()]);
const dir = path.join(__dirname, '..', 'conteos');
fs.mkdirSync(dir, {recursive:true});
fs.writeFileSync(path.join(dir, archivo + '.txt'), datos.toString('base64url') + '\n');
console.log('https://juanesteban201723-boop.github.io/nuvora-app/?v=' + archivo + '#carga=' + archivo + '.' + llave.toString('base64url'));
