const assert = require('node:assert/strict');
const html = require('node:fs').readFileSync('localecheck.html', 'utf8');
const core = html.split('<script id="core">')[1].split('</script>')[0];
const check = new Function(core + ';return check')();
assert.deepEqual(check(['{a}{b}', null], ['{b}{a}', null]), []);
assert.deepEqual(check({'a/b~': [true]}, {'a/b~': [1]}), ['/a~1b~0/0 — разные типы']);
assert.deepEqual(check({constructor:1}, {other:1}), ['/constructor — нет перевода','/other — лишний ключ']);
assert.deepEqual(check(['{n}{n}', 'x'], ['{n}', ' ']), ['/0 — разные переменные','/1 — пустой перевод']);

const fields = [{value:''}, {value:''}];
const controls = {pre:{}, '#demo':{}, '#run':{click(){this.onclick();}}};
const ui = html.split('<script>')[1].split('</script>')[0];
new Function('document', core + '\n' + ui)({
  querySelectorAll: () => fields,
  querySelector: key => controls[key]
});
controls['#demo'].onclick();
assert.match(controls.pre.textContent, /проблем: 2/);
fields[1].value = '{';
controls['#run'].click();
assert.match(controls.pre.textContent, /Перевод — проверьте/);
fields[1].value = fields[0].value;
controls['#run'].click();
assert.equal(controls.pre.textContent, 'Расхождений не найдено');
