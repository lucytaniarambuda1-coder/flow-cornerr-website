// Career Guidance > After Matric: APS calculator and bursary closing labels.
// Marks stay in the browser: nothing is saved or sent.
(function () {
  var $ = function (id) { return document.getElementById(id); };

  // Bursary badges switch to "Closed for 2027" once their date has passed.
  document.querySelectorAll('[data-closes]').forEach(function (el) {
    if (Date.now() > new Date(el.dataset.closes).getTime()) el.textContent = 'Closed for 2027';
  });

  if (!$('mathsType')) return;
  var names = { maths: 'Mathematics', lit: 'Mathematical Literacy', tech: 'Technical Mathematics' };
  var six = ['maths', 'eng', 'lang', 's1', 's2', 's3'], all = six.concat('lo');

  // null = empty, NaN = not a whole number from 0 to 100
  function mark(k) {
    var el = $('aps-' + k);
    if (el.validity.badInput) return NaN;
    if (el.value === '') return null;
    var n = Number(el.value);
    return Number.isInteger(n) && n >= 0 && n <= 100 ? n : NaN;
  }
  // UJ and UP: 7-point scale, six subjects, no Life Orientation
  function nsc(n) { return n >= 80 ? 7 : n >= 30 ? Math.floor(n / 10) - 1 : 1; }
  // Wits: 8-point scale, +2 for English and Mathematics from 60%, reduced Life Orientation
  function witsBase(n) { return n >= 90 ? 8 : n >= 40 ? Math.floor(n / 10) - 1 : 0; }

  function update() {
    var type = $('mathsType').value, m = {};
    all.forEach(function (k) { m[k] = mark(k); });
    $('aps-maths-label').textContent = names[type];
    var bad = all.some(function (k) { return Number.isNaN(m[k]); });
    var has = function (ks) { return !bad && ks.every(function (k) { return m[k] !== null; }); };
    var okS = has(six), okW = has(all);
    $('aps-std').textContent = okS ? six.reduce(function (t, k) { return t + nsc(m[k]); }, 0) : '–';
    $('aps-std-note').textContent = okS ? 'out of 42. Life Orientation is not counted.' : 'Enter your six subjects, without Life Orientation.';
    $('aps-wits').textContent = okW ? all.reduce(function (t, k) {
      var p = witsBase(m[k]);
      if (k === 'lo') return t + Math.max(0, p - 4);
      return t + p + (m[k] >= 60 && (k === 'eng' || (k === 'maths' && type === 'maths')) ? 2 : 0);
    }, 0) : '–';
    $('aps-wits-note').textContent = !okW ? 'Enter all seven subjects.' : type === 'maths' ? 'points, including Life Orientation.' : 'points. Estimate only: no maths bonus is added for this subject.';
    $('aps-message').textContent = bad ? 'Please use whole numbers from 0 to 100.' : 'Your marks stay in your browser. Nothing is saved or sent.';
  }

  $('mathsType').addEventListener('change', update);
  all.forEach(function (k) { $('aps-' + k).addEventListener('input', update); });
  $('aps-clear').addEventListener('click', function () {
    all.forEach(function (k) { $('aps-' + k).value = ''; });
    update();
  });
  update();
})();
