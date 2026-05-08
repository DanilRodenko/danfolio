const fileInput  = document.getElementById('file-input');
const dropZone   = document.getElementById('drop-zone');
const filename   = document.getElementById('filename');
const previewWrap = document.getElementById('preview-wrap');
const previewImg  = document.getElementById('preview-img');
const extractBtn  = document.getElementById('extract-btn');
const loader      = document.getElementById('loader');
const resultWrap  = document.getElementById('result-wrap');

let selectedFile = null;

fileInput.addEventListener('change', e => handleFile(e.target.files[0]));

dropZone.addEventListener('dragover', e => {
  e.preventDefault();
  dropZone.classList.add('dragover');
});
dropZone.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));
dropZone.addEventListener('drop', e => {
  e.preventDefault();
  dropZone.classList.remove('dragover');
  handleFile(e.dataTransfer.files[0]);
});

function handleFile(file) {
  if (!file) return;
  selectedFile = file;
  filename.textContent = file.name;
  extractBtn.disabled = false;
  const reader = new FileReader();
  reader.onload = e => {
    previewImg.src = e.target.result;
    previewWrap.style.display = 'block';
  };
  reader.readAsDataURL(file);
  resultWrap.style.display = 'none';
  resultWrap.innerHTML = '';
}

extractBtn.addEventListener('click', async () => {
  if (!selectedFile) return;

  extractBtn.disabled = true;
  loader.style.display = 'block';
  resultWrap.style.display = 'none';
  resultWrap.innerHTML = '';

  const formData = new FormData();
  formData.append('file', selectedFile);

  try {
      const res = await fetch('/api/scanreceipt/extract', { method: 'POST', body: formData });
      const data = await res.json();
    loader.style.display = 'none';
    renderResult(data);
  } catch (err) {
    loader.style.display = 'none';
    resultWrap.innerHTML = `<div class="error-box">❌ Failed to connect to the server.</div>`;
    resultWrap.style.display = 'block';
  } finally {
    extractBtn.disabled = false;
  }
});

function renderResult(data) {
  if (data.error) {
    resultWrap.innerHTML = `<div class="error-box">❌ ${data.error}</div>`;
    resultWrap.style.display = 'block';
    return;
  }

  const currency = data.currency || '';
  const total    = data.total != null ? `${currency} ${data.total}` : 'N/A';
  const vendor   = data.vendor || 'N/A';
  const date     = data.date   || 'N/A';
  const items    = Array.isArray(data.items) ? data.items : [];

  let itemsHTML = '';
  if (items.length) {
    itemsHTML = `
      <div class="items-wrap fade-up">
        <div class="items-header">Items (${items.length})</div>
        ${items.map(i => `
          <div class="item-row">
            <span>${i.name || '—'}</span>
            <span class="item-price">${currency} ${i.price != null ? i.price : '—'}</span>
          </div>
        `).join('')}
      </div>`;
  }

  resultWrap.innerHTML = `
    <div class="result-label">Extracted Data</div>
    <div class="result-cards fade-up">
      <div class="card">
        <div class="card-label">Vendor</div>
        <div class="card-value">${vendor}</div>
      </div>
      <div class="card">
        <div class="card-label">Date</div>
        <div class="card-value">${date}</div>
      </div>
      <div class="card total">
        <div class="card-label">Total</div>
        <div class="card-value">${total}</div>
      </div>
      <div class="card">
        <div class="card-label">Currency</div>
        <div class="card-value">${currency || 'N/A'}</div>
      </div>
    </div>
    ${itemsHTML}
    <div class="result-label" style="margin-top:1.5rem">Raw JSON</div>
    <div class="raw-json fade-up">${JSON.stringify(data, null, 2)}</div>
  `;
  resultWrap.style.display = 'block';
}