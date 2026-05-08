// Image preview handle karne ke liye
function handleFile(input) {
    const preview = document.getElementById('imagePreview');
    const previewImg = document.getElementById('previewImg');
    const uploadArea = document.getElementById('uploadArea');

    if (input.files && input.files[0]) {
        const reader = new FileReader();
        reader.onload = function(e) {
            previewImg.src = e.target.result;
            preview.classList.remove('hidden');
            uploadArea.classList.add('hidden');
        }
        reader.readAsDataURL(input.files[0]);
    }
}

// Asli function jo click par chalega
async function generateCaptions() {
    const fileInput = document.getElementById('fileInput');
    const resultDiv = document.getElementById('captionsContainer');
    const loading = document.getElementById('loadingOverlay');
    const btn = document.getElementById('generateBtn');

    if (!fileInput.files[0]) {
        alert("Pehle image toh select karo Ahmer bhai!");
        return;
    }

    // Show loading
    loading.classList.remove('hidden');
    btn.disabled = true;

    const formData = new FormData();
    formData.append('image', fileInput.files[0]);

    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (data.success) {
            // Result dikhana
            resultDiv.innerHTML = `
                <div style="background: #eef2ff; padding: 20px; border-radius: 12px; border-left: 5px solid #667eea;">
                    <h4 style="margin-top:0; color:#4338ca;">✨ Your AI Captions:</h4>
                    <p style="white-space: pre-wrap; font-size: 16px; line-height: 1.6;">${data.captions}</p>
                </div>
            `;
        } else {
            resultDiv.innerHTML = `<p style="color:red;">❌ Error: ${data.error}</p>`;
        }
    } catch (error) {
        resultDiv.innerHTML = `<p style="color:red;">❌ Server Connection Failed!</p>`;
        console.error(error);
    } finally {
        loading.classList.add('hidden');
        btn.disabled = false;
    }
}