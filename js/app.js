// ================================================
//  app.js — UI Logic
//  Sends team stats to Flask ML backend API
//  and displays the prediction result
// ================================================

const API_URL = 'http://localhost:5000/predict';

function getInputs() {
  const ids = ['a_wr','a_kd','a_form','a_rank','b_wr','b_kd','b_form','b_rank'];
  const vals = {};
  for (const id of ids) {
    const v = parseFloat(document.getElementById(id).value);
    if (isNaN(v)) return { valid: false };
    vals[id] = v;
  }
  return {
    valid: true,
    nameA: document.getElementById('teamA').value.trim() || 'Team A',
    nameB: document.getElementById('teamB').value.trim() || 'Team B',
    ...vals
  };
}

function applyCardStyles(probA, probB) {
  const cardA = document.getElementById('card-a');
  const cardB = document.getElementById('card-b');
  const nameAEl = document.getElementById('res-nameA');
  const nameBEl = document.getElementById('res-nameB');
  const probAEl = document.getElementById('res-probA');
  const probBEl = document.getElementById('res-probB');

  if (probA >= probB) {
    cardA.className = 'prob-card winner';
    cardB.className = 'prob-card loser';
    nameAEl.style.color = 'var(--win)'; probAEl.style.color = 'var(--win)';
    nameBEl.style.color = 'var(--lose)'; probBEl.style.color = 'var(--lose)';
  } else {
    cardA.className = 'prob-card loser';
    cardB.className = 'prob-card winner';
    nameAEl.style.color = 'var(--lose)'; probAEl.style.color = 'var(--lose)';
    nameBEl.style.color = 'var(--win)'; probBEl.style.color = 'var(--win)';
  }
}

function updateDots(confidence) {
  const levels = { 'Very Low': 1, 'Low': 2, 'Medium': 3, 'High': 4, 'Very High': 5 };
  const level = levels[confidence] || 1;
  document.querySelectorAll('.conf-dot').forEach((d, i) => {
    d.classList.toggle('active', i < level);
  });
}

function showError(msg) {
  const el = document.getElementById('error');
  el.textContent = '⚠ ' + msg;
  el.style.display = 'block';
}

async function predict() {
  const input = getInputs();
  const errorEl = document.getElementById('error');
  errorEl.style.display = 'none';

  if (!input.valid) {
    showError('Please fill in all fields with valid values.');
    return;
  }

  // Show loading state
  const btn = document.getElementById('predict-btn');
  btn.textContent = 'PREDICTING...';
  btn.disabled = true;

  try {
    // Call the Flask ML backend
    const response = await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        a_wr:   input.a_wr,
        a_kd:   input.a_kd,
        a_form: input.a_form,
        a_rank: input.a_rank,
        b_wr:   input.b_wr,
        b_kd:   input.b_kd,
        b_form: input.b_form,
        b_rank: input.b_rank,
      })
    });

    if (!response.ok) throw new Error('Server error');
    const data = await response.json();

    const probA = data.prob_a;
    const probB = data.prob_b;
    const winner = data.winner === 'A' ? input.nameA : input.nameB;

    // Populate result
    document.getElementById('winner-name').textContent = winner.toUpperCase();
    document.getElementById('res-nameA').textContent   = input.nameA.toUpperCase();
    document.getElementById('res-nameB').textContent   = input.nameB.toUpperCase();
    document.getElementById('res-probA').textContent   = probA + '%';
    document.getElementById('res-probB').textContent   = probB + '%';
    document.getElementById('bar-labelA').textContent  = input.nameA;
    document.getElementById('bar-labelB').textContent  = input.nameB;
    document.getElementById('conf-text').textContent   = data.confidence;

    applyCardStyles(probA, probB);
    updateDots(data.confidence);

    document.getElementById('form-section').style.display = 'none';
    document.getElementById('result').style.display = 'block';

    setTimeout(() => {
      document.getElementById('split-fill').style.width = probA + '%';
    }, 100);

  } catch (err) {
    showError('Cannot connect to ML backend. Make sure backend/app.py is running on port 5000.');
  } finally {
    btn.textContent = 'PREDICT MATCH';
    btn.disabled = false;
  }
}

function reset() {
  document.getElementById('form-section').style.display = 'block';
  document.getElementById('result').style.display = 'none';
  document.getElementById('split-fill').style.width = '0%';
}
