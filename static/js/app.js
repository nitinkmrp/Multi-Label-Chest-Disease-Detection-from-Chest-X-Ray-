// ChestAI — Multi-Label Detection Frontend
'use strict';

let predData = null;
let activeDisease = null;
let selectedFile = null;
let selectedSampleId = null;

document.addEventListener('DOMContentLoaded', () => {
    initTabs();
    initDropzone();
    initSlider();
    loadSamples();
    loadMetrics();
});

/* ── TAB NAVIGATION ── */
function initTabs() {
    document.querySelectorAll('.nav-tab').forEach(tab => {
        tab.addEventListener('click', () => {
            document.querySelectorAll('.nav-tab').forEach(t => t.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            tab.classList.add('active');
            document.getElementById(tab.dataset.tab).classList.add('active');
        });
    });
}

/* ── DROPZONE ── */
function initDropzone() {
    const dz = document.getElementById('uploadDropzone');
    const inp = document.getElementById('fileInput');

    dz.addEventListener('click', () => inp.click());
    dz.addEventListener('dragover', e => { e.preventDefault(); dz.classList.add('drag-over'); });
    dz.addEventListener('dragleave', () => dz.classList.remove('drag-over'));
    dz.addEventListener('drop', e => {
        e.preventDefault();
        dz.classList.remove('drag-over');
        if (e.dataTransfer.files[0]) handleFile(e.dataTransfer.files[0]);
    });
    inp.addEventListener('change', e => { if (e.target.files[0]) handleFile(e.target.files[0]); });
}

function handleFile(file) {
    selectedFile = file;
    selectedSampleId = null;
    document.querySelectorAll('.sample-card').forEach(c => c.classList.remove('selected'));
    const reader = new FileReader();
    reader.onload = e => showPreview(e.target.result, file.name);
    reader.readAsDataURL(file);
}

function showPreview(src, name) {
    document.getElementById('uploadDropzone').style.display = 'none';
    const wrap = document.getElementById('previewWrap');
    wrap.style.display = 'flex';
    document.getElementById('previewImg').src = src;
    document.getElementById('previewFilename').textContent = name || 'Sample X-Ray';
    document.getElementById('runPredictBtn').disabled = false;
}

function resetUpload() {
    selectedFile = null;
    selectedSampleId = null;
    document.getElementById('fileInput').value = '';
    document.getElementById('uploadDropzone').style.display = 'block';
    document.getElementById('previewWrap').style.display = 'none';
    document.getElementById('runPredictBtn').disabled = true;
    document.querySelectorAll('.sample-card').forEach(c => c.classList.remove('selected'));
    // Reset results panel
    document.getElementById('emptyState').style.display = 'flex';
    document.getElementById('resultsContent').style.display = 'none';
    predData = null;
    activeDisease = null;
}

/* ── SLIDER ── */
function initSlider() {
    const slider = document.getElementById('thresholdSlider');
    const val = document.getElementById('thresholdValue');
    slider.addEventListener('input', e => val.textContent = parseFloat(e.target.value).toFixed(2));
}

/* ── LOAD SAMPLES ── */
async function loadSamples() {
    try {
        const res = await fetch('/api/samples');
        const samples = await res.json();
        const grid = document.getElementById('samplesGrid');
        grid.innerHTML = '';

        samples.forEach(s => {
            const card = document.createElement('div');
            card.className = 'sample-card';
            card.dataset.id = s.id;
            card.innerHTML = `
                <img src="${s.url}" class="sample-thumb" alt="${s.title}" onerror="this.style.display='none'">
                <div class="sample-info">
                    <div class="sample-title">${s.title}</div>
                    <div class="sample-subtitle">${s.subtitle}</div>
                </div>`;
            card.addEventListener('click', () => {
                document.querySelectorAll('.sample-card').forEach(c => c.classList.remove('selected'));
                card.classList.add('selected');
                selectedSampleId = s.id;
                selectedFile = null;
                showPreview(s.url, s.title);
            });
            grid.appendChild(card);
        });
    } catch (e) {
        document.getElementById('samplesGrid').innerHTML = '<p style="color:var(--subtle);font-size:.78rem">Could not load samples.</p>';
    }
}

/* ── RUN PREDICTION ── */
async function runPrediction() {
    if (!selectedFile && !selectedSampleId) return;

    const spinner = document.getElementById('loadingSpinner');
    const btn = document.getElementById('runPredictBtn');
    const btnLabel = document.getElementById('btnLabel');
    const threshold = parseFloat(document.getElementById('thresholdSlider').value);

    spinner.style.display = 'flex';
    btn.disabled = true;
    btnLabel.textContent = 'Analyzing…';

    const form = new FormData();
    form.append('threshold', threshold);
    if (selectedFile) form.append('file', selectedFile);
    else form.append('sample_name', selectedSampleId);

    try {
        const res = await fetch('/api/predict', { method: 'POST', body: form });
        if (!res.ok) {
            const err = await res.json();
            throw new Error(err.detail || `HTTP ${res.status}`);
        }
        predData = await res.json();
        renderResults(predData);
        renderGradcamPanel(predData);
    } catch (err) {
        showError(err.message);
    } finally {
        spinner.style.display = 'none';
        btn.disabled = false;
        btnLabel.textContent = 'Run AI Diagnosis';
    }
}

/* ── RENDER RESULTS ── */
let currentCamMode = 'overlay';
let currentOpacity = 0.70;

function renderResults(data) {
    document.getElementById('emptyState').style.display = 'none';
    document.getElementById('resultsContent').style.display = 'block';
    document.getElementById('thresholdBadge').textContent = `τ = ${data.threshold_used.toFixed(2)}`;
    document.getElementById('reportCutoffVal').textContent = data.threshold_used.toFixed(2);

    const detected = data.predictions.filter(p => p.is_detected);
    const n = detected.length;
    document.getElementById('detectedCountLabel').textContent = n;

    // Generate AI Radiology Impression Report
    generateRadiologyReport(data, detected);

    // Alert banner
    const banner = document.getElementById('alertBanner');
    if (n === 0) {
        banner.className = 'alert alert-ok';
        banner.innerHTML = `<span>✅</span><div><strong>No positive findings</strong> detected above ${(data.threshold_used*100).toFixed(0)}% threshold. Radiograph appears unremarkable for screened conditions.</div>`;
    } else if (n === 1) {
        banner.className = 'alert alert-warn';
        banner.innerHTML = `<span>⚠️</span><div><strong>1 positive finding (${detected[0].disease})</strong> identified above cutoff threshold — clinical correlation recommended.</div>`;
    } else {
        const names = detected.map(d => d.disease).join(', ');
        banner.className = 'alert alert-danger';
        banner.innerHTML = `<span>🚨</span><div><strong>${n} co-occurring pathologies (${names})</strong> detected — urgent multi-specialist clinical evaluation advised.</div>`;
    }

    // Disease cards
    const list = document.getElementById('diseaseListContainer');
    list.innerHTML = '';

    // Sort: detected first, then by confidence desc
    const sorted = [...data.predictions].sort((a, b) => {
        if (a.is_detected !== b.is_detected) return a.is_detected ? -1 : 1;
        return b.confidence_percent - a.confidence_percent;
    });

    sorted.forEach(item => {
        const fillClass = item.risk_level === 'High' ? 'fill-high' : (item.risk_level === 'Moderate' ? 'fill-mod' : 'fill-low');
        const card = document.createElement('div');
        card.className = `disease-card${item.is_detected ? ' detected' : ''}`;
        card.dataset.disease = item.disease;
        card.innerHTML = `
            <div class="d-top">
                <div class="d-name">${item.full_name} (${item.disease})</div>
                <div class="d-badge ${item.is_detected ? 'badge-pos' : 'badge-neg'}">
                    ${item.is_detected ? '▲ POSITIVE' : '✓ CLEAR'} &nbsp;${item.confidence_percent}%
                </div>
            </div>
            <div class="d-bar"><div class="d-fill ${fillClass}" style="width:${item.confidence_percent}%"></div></div>
            <div class="d-meta"><strong>Clinical Note:</strong> ${item.description}</div>
            <div class="d-rec">💡 <strong>Action:</strong> ${item.recommendation}</div>`;

        card.addEventListener('click', () => {
            selectDisease(item.disease);
            document.getElementById('navGradcam').click();
        });
        list.appendChild(card);
    });

    if (data.predictions.length > 0) activeDisease = data.predictions[0].disease;
}

/* ── AI RADIOLOGY IMPRESSION GENERATOR ── */
function generateRadiologyReport(data, detected) {
    const statusBadge = document.getElementById('reportStatusBadge');
    const reportText = document.getElementById('reportText');

    if (detected.length === 0) {
        statusBadge.className = 'report-status-badge status-clear';
        statusBadge.textContent = 'NORMAL / CLEAR';
        reportText.innerHTML = `
            <strong>IMPRESSION:</strong> No radiographically significant abnormalities detected across the 6 target thoracic categories at a threshold of <code>τ = ${data.threshold_used.toFixed(2)}</code>.<br>
            <strong>FINDINGS:</strong> Lung zones appear clear without focal consolidation, pleural effusion, or mass lesions. Cardiac silhouette within normal limits.
        `;
    } else if (detected.length === 1) {
        const primary = detected[0];
        statusBadge.className = primary.confidence_percent >= 70 ? 'report-status-badge status-critical' : 'report-status-badge status-warn';
        statusBadge.textContent = primary.confidence_percent >= 70 ? 'ELEVATED RISK' : 'MODERATE FINDING';
        reportText.innerHTML = `
            <strong>IMPRESSION:</strong> High likelihood of <strong>${primary.full_name} (${primary.disease})</strong> detected with <strong>${primary.confidence_percent}% confidence</strong>.<br>
            <strong>CLINICAL ACTION:</strong> ${primary.recommendation} Visual localization is available on the Grad-CAM tab.
        `;
    } else {
        statusBadge.className = 'report-status-badge status-critical';
        statusBadge.textContent = 'MULTI-PATHOLOGY DETECTED';
        const primary = detected[0];
        const secondary = detected.slice(1).map(d => `${d.disease} (${d.confidence_percent}%)`).join(', ');
        reportText.innerHTML = `
            <strong>IMPRESSION:</strong> Multi-pathology radiograph showing primary evidence of <strong>${primary.full_name} (${primary.confidence_percent}%)</strong>, with co-occurring <strong>${secondary}</strong>.<br>
            <strong>RECOMMENDATION:</strong> Comprehensive diagnostic workup and correlation with patient symptoms & lab findings is urgently recommended.
        `;
    }
}

function copyRadiologyReport() {
    const text = document.getElementById('reportText').innerText;
    navigator.clipboard.writeText(text).then(() => {
        const btn = document.querySelector('.btn-copy-report');
        btn.textContent = '✅ Copied!';
        setTimeout(() => btn.textContent = '📋 Copy Report', 2000);
    });
}

/* ── GRAD-CAM EXPLAINABILITY ── */
function renderGradcamPanel(data) {
    const pills = document.getElementById('gradcamPillSelectors');
    const controls = document.getElementById('heatmapControlsBar');
    pills.innerHTML = '';
    controls.style.display = 'flex';

    data.predictions.forEach(p => {
        const btn = document.createElement('button');
        btn.className = `pill${p.disease === activeDisease ? ' active' : ''}`;
        btn.dataset.disease = p.disease;
        btn.textContent = `${p.disease} · ${p.confidence_percent}%`;
        btn.addEventListener('click', () => selectDisease(p.disease));
        pills.appendChild(btn);
    });

    // Initialize opacity slider listener
    const opacitySlider = document.getElementById('heatmapOpacitySlider');
    opacitySlider.oninput = (e) => {
        currentOpacity = parseFloat(e.target.value) / 100;
        document.getElementById('opacityValText').textContent = `${e.target.value}%`;
        const over = document.getElementById('gradcamOverlayImg');
        over.style.opacity = currentOpacity;
    };

    updateCamView();
}

function setCamMode(mode) {
    currentCamMode = mode;
    document.getElementById('btnToggleOverlay').classList.toggle('active', mode === 'overlay');
    document.getElementById('btnToggleBlend').classList.toggle('active', mode === 'blend');

    const grid = document.getElementById('gradcamGrid');
    const origFrame = grid.children[0];
    const heatLabel = document.getElementById('camHeatLabel');

    if (mode === 'blend') {
        origFrame.style.display = 'none';
        grid.style.gridTemplateColumns = '1fr';
        heatLabel.textContent = 'Blended Heatmap View (Adjust opacity slider above)';
    } else {
        origFrame.style.display = 'flex';
        grid.style.gridTemplateColumns = '1fr 1fr';
        heatLabel.textContent = 'Grad-CAM Heatmap Overlay';
    }
}

function selectDisease(name) {
    activeDisease = name;
    document.querySelectorAll('#gradcamPillSelectors .pill').forEach(p => {
        p.classList.toggle('active', p.dataset.disease === name);
    });
    updateCamView();
}

function updateCamView() {
    if (!predData || !activeDisease) return;

    const orig = document.getElementById('gradcamOriginalImg');
    const over = document.getElementById('gradcamOverlayImg');
    const lbl  = document.getElementById('activeDiseaseLabel');

    // Hide empty placeholders
    document.getElementById('camEmptyOrig').style.display = 'none';
    document.getElementById('camEmptyHeat').style.display = 'none';

    // Set original image
    orig.src = predData.original_image_b64 || '';

    // Look up gradcam data by exact disease key
    const camData = predData.gradcam && predData.gradcam[activeDisease];

    if (camData && camData.overlay_b64) {
        over.src = '';
        requestAnimationFrame(() => {
            over.src = camData.overlay_b64;
            over.style.opacity = currentOpacity;
        });
        lbl.textContent = `Grad-CAM: ${activeDisease}`;
    } else {
        over.src = '';
        document.getElementById('camEmptyHeat').style.display = 'flex';
        lbl.textContent = `No heatmap for ${activeDisease}`;
    }
}

/* ── METRICS ── */
async function loadMetrics() {
    try {
        const res = await fetch('/api/metrics');
        const data = await res.json();
        if (data.error) return;

        document.getElementById('statMeanAuroc').textContent = data.mean_auroc?.toFixed(4) ?? '--';
        document.getElementById('statMacroF1').textContent = data.macro_f1?.toFixed(4) ?? '--';
        document.getElementById('statPrecision').textContent = data.macro_precision?.toFixed(4) ?? '--';
        document.getElementById('statHamming').textContent = data.hamming_loss?.toFixed(4) ?? '--';

        const tbody = document.getElementById('metricsTableBody');
        tbody.innerHTML = '';
        for (const [disease, m] of Object.entries(data.per_class || {})) {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${disease}</strong></td>
                <td style="color:var(--cyan);font-weight:700">${m.auroc?.toFixed(4)}</td>
                <td>${m.precision?.toFixed(4)}</td>
                <td>${m.recall?.toFixed(4)}</td>
                <td style="color:var(--emerald);font-weight:700">${m.f1_score?.toFixed(4)}</td>`;
            tbody.appendChild(tr);
        }
    } catch (e) {
        document.getElementById('metricsTableBody').innerHTML =
            '<tr><td colspan="5" class="table-empty">Metrics not available — train the model first.</td></tr>';
    }
}

/* ── ERROR ── */
function showError(msg) {
    document.getElementById('emptyState').style.display = 'none';
    document.getElementById('resultsContent').style.display = 'block';
    const banner = document.getElementById('alertBanner');
    banner.className = 'alert alert-danger';
    banner.innerHTML = `<span>❌</span><div><strong>Inference failed:</strong> ${msg}</div>`;
    document.getElementById('diseaseListContainer').innerHTML = '';
}
