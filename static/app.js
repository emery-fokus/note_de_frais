const fileInput = document.getElementById("file-input");
const dropzone = document.getElementById("dropzone");
const dropzoneEmpty = document.getElementById("dropzone-empty");
const previewImg = document.getElementById("preview-img");
const btnAnalyser = document.getElementById("btn-analyser");
const btnChange = document.getElementById("btn-change");
const btnReset = document.getElementById("btn-reset");
const btnEnregistrer = document.getElementById("btn-enregistrer");
const cardUpload = document.getElementById("card-upload");
const cardResult = document.getElementById("card-result");
const resultForm = document.getElementById("result-form");
const confianceBadge = document.getElementById("confiance-badge");
const toast = document.getElementById("toast");
const stepperFill = document.getElementById("stepper-fill");
const label1 = document.getElementById("label-1");
const label2 = document.getElementById("label-2");

let currentFile = null;
let toastTimer = null;

function setStep(step) {
  const widths = { start: 8, selected: 35, result: 100 };
  stepperFill.style.width = widths[step] + "%";
  label2.classList.toggle("is-active", step === "result");
  label1.classList.toggle("is-active", step !== "result");
}

function showToast(message, type) {
  toast.textContent = message;
  toast.className = "toast" + (type ? " " + type : "");
  toast.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { toast.hidden = true; }, 3500);
}

function setLoading(button, loading) {
  button.classList.toggle("is-loading", loading);
  button.disabled = loading;
}

function selectFile(file) {
  if (!file || !file.type.startsWith("image/")) return;
  currentFile = file;
  const url = URL.createObjectURL(file);
  previewImg.src = url;
  previewImg.hidden = false;
  dropzoneEmpty.hidden = true;
  btnChange.hidden = false;
  btnAnalyser.disabled = false;
  setStep("selected");
}

dropzone.addEventListener("click", (e) => {
  e.preventDefault();
  fileInput.click();
});

fileInput.addEventListener("change", () => {
  if (fileInput.files[0]) selectFile(fileInput.files[0]);
});

["dragenter", "dragover"].forEach((evt) => {
  dropzone.addEventListener(evt, (e) => {
    e.preventDefault();
    dropzone.classList.add("dragover");
  });
});

["dragleave", "drop"].forEach((evt) => {
  dropzone.addEventListener(evt, (e) => {
    e.preventDefault();
    dropzone.classList.remove("dragover");
  });
});

dropzone.addEventListener("drop", (e) => {
  const file = e.dataTransfer.files[0];
  if (file) selectFile(file);
});

btnChange.addEventListener("click", (e) => {
  e.preventDefault();
  fileInput.click();
});

btnAnalyser.addEventListener("click", async () => {
  if (!currentFile) return;
  setLoading(btnAnalyser, true);
  try {
    const formData = new FormData();
    formData.append("fichier", currentFile);
    const res = await fetch("/analyser", { method: "POST", body: formData });
    if (!res.ok) throw new Error("Échec de l'analyse (" + res.status + ")");
    const data = await res.json();
    fillForm(data);
    cardResult.hidden = false;
    setStep("result");
    cardResult.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (err) {
    showToast(err.message || "Erreur lors de l'analyse", "error");
  } finally {
    setLoading(btnAnalyser, false);
  }
});

function fillForm(data) {
  resultForm.elements["type_document"].value = data.type_document || "autre";
  resultForm.elements["fournisseur"].value = data.fournisseur || "";
  resultForm.elements["date"].value = data.date || "";
  resultForm.elements["montant_ttc"].value = data.montant_ttc ?? "";
  resultForm.elements["devise"].value = data.devise || "EUR";
  resultForm.elements["tva"].value = data.tva ?? "";
  resultForm.elements["description"].value = data.description || "";

  const confiance = (data.confiance || "").toLowerCase();
  confianceBadge.textContent = confiance ? "Confiance " + confiance : "";
  confianceBadge.className = "confidence-badge " + confiance;
}

function readForm() {
  const fd = new FormData(resultForm);
  const data = Object.fromEntries(fd.entries());
  if (data.montant_ttc !== "") data.montant_ttc = parseFloat(data.montant_ttc);
  if (data.tva !== "") data.tva = parseFloat(data.tva);
  else data.tva = null;
  return data;
}

btnEnregistrer.addEventListener("click", async () => {
  if (!currentFile) return;
  setLoading(btnEnregistrer, true);
  try {
    const formData = new FormData();
    formData.append("fichier", currentFile);
    formData.append("data", JSON.stringify(readForm()));
    const res = await fetch("/enregistrer", { method: "POST", body: formData });
    if (!res.ok) throw new Error("Échec de l'enregistrement (" + res.status + ")");
    showToast("Note de frais enregistrée ✓", "success");
    resetAll();
  } catch (err) {
    showToast(err.message || "Erreur lors de l'enregistrement", "error");
  } finally {
    setLoading(btnEnregistrer, false);
  }
});

btnReset.addEventListener("click", (e) => {
  e.preventDefault();
  resetAll();
});

function resetAll() {
  currentFile = null;
  fileInput.value = "";
  previewImg.src = "";
  previewImg.hidden = true;
  dropzoneEmpty.hidden = false;
  btnChange.hidden = true;
  btnAnalyser.disabled = true;
  cardResult.hidden = true;
  resultForm.reset();
  setStep("start");
  cardUpload.scrollIntoView({ behavior: "smooth", block: "start" });
}
