
// --- GLOBAL VARIABLES & SETUP ---
let stream;
let mediaRecorder;
let recordedChunks = [];
let recordedVideoBlob = null; // <-- To store the recorded video blob
let capturedPhotoDataUrl = null;
let liveMap, liveMarker;
let currentUserPosition = { lat: 26.9124, lng: 75.7873 }; // Default to Jaipur, India

// Initialize EmailJS - IMPORTANT: Replace with your Public Key
emailjs.init({ publicKey: "M3z7fve1yhJUTZlqN" });

// --- DOM ELEMENT SELECTORS ---
const el = (id) => document.getElementById(id);
const videoFeed = el('video-feed'), capturedPhotoImg = el('captured-photo');
const photoCanvas = el('photo-canvas'), startCameraBtn = el('start-camera-btn');
const takePhotoBtn = el('take-photo-btn'), emailInput = el('email-input');
const sendEmailBtn = el('send-email-btn'), photoOutput = el('photo-output');

const videoRecordFeed = el('video-record-feed'), startRecordingBtn = el('start-recording-btn');
const stopRecordingBtn = el('stop-recording-btn'), videoEmailInput = el('video-email-input');
const sendVideoBtn = el('send-video-btn');

// --- MODULE 1: PHOTO CAPTURE & EMAIL ---
startCameraBtn.addEventListener('click', async () => {
    try {
        if (stream) stream.getTracks().forEach(track => track.stop());
        stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: false });
        videoFeed.srcObject = stream;
        videoFeed.style.display = 'block';
        capturedPhotoImg.style.display = 'none';
        takePhotoBtn.disabled = false;
        photoOutput.textContent = 'Camera started.';
    } catch (err) {
        photoOutput.textContent = `Error: ${err.message}`;
    }
});

takePhotoBtn.addEventListener('click', () => {
    photoCanvas.width = videoFeed.videoWidth;
    photoCanvas.height = videoFeed.videoHeight;
    photoCanvas.getContext('2d').drawImage(videoFeed, 0, 0, photoCanvas.width, photoCanvas.height);
    capturedPhotoDataUrl = photoCanvas.toDataURL('image/jpeg');
    capturedPhotoImg.src = capturedPhotoDataUrl;
    capturedPhotoImg.style.display = 'block';
    videoFeed.style.display = 'none';
    stream.getTracks().forEach(track => track.stop());
    takePhotoBtn.disabled = true;
    emailInput.disabled = false;
    sendEmailBtn.disabled = false;
    photoOutput.textContent = 'Photo captured! Ready to send.';
});

sendEmailBtn.addEventListener('click', () => {
    const email = emailInput.value;
    if (!email || !capturedPhotoDataUrl) {
        photoOutput.textContent = 'Enter a valid email and take a photo.';
        return;
    }
    photoOutput.textContent = 'Sending...';
    // IMPORTANT: Set up a template on EmailJS that accepts 'to_email' and 'photo_attachment'
    const templateParams = { to_email: email, photo_attachment: capturedPhotoDataUrl.split(',')[1] };
    // IMPORTANT: Replace 'YOUR_SERVICE_ID' and 'YOUR_PHOTO_TEMPLATE_ID'
    emailjs.send('YOUR_SERVICE_ID', 'YOUR_PHOTO_TEMPLATE_ID', templateParams)
        .then(res => photoOutput.textContent = `Success! Email sent to ${email}.`,
              err => photoOutput.textContent = `Error: ${JSON.stringify(err)}`);
});

// --- MODULE 2: VIDEO RECORDING & EMAIL ---
startRecordingBtn.addEventListener('click', async () => {
    try {
        if (stream) stream.getTracks().forEach(track => track.stop());
        stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: true });
        videoRecordFeed.srcObject = stream;
        videoRecordFeed.muted = true;
        videoRecordFeed.controls = false;
        
        recordedChunks = [];
        recordedVideoBlob = null;
        mediaRecorder = new MediaRecorder(stream, { mimeType: 'video/webm' });
        mediaRecorder.ondataavailable = e => recordedChunks.push(e.data);
        
        mediaRecorder.onstop = () => {
            recordedVideoBlob = new Blob(recordedChunks, { type: 'video/webm' });
            videoRecordFeed.srcObject = null;
            videoRecordFeed.src = URL.createObjectURL(recordedVideoBlob);
            videoRecordFeed.muted = false;
            videoRecordFeed.controls = true;
            stream.getTracks().forEach(track => track.stop());
            sendVideoBtn.disabled = false;
            videoEmailInput.disabled = false;
            el('video-output').textContent = 'Recording stopped. Ready to send.';
        };
        
        mediaRecorder.start();
        startRecordingBtn.disabled = true;
        stopRecordingBtn.disabled = false;
        sendVideoBtn.disabled = true;
        videoEmailInput.disabled = true;
        el('video-output').textContent = 'Recording started...';
    } catch (err) {
        el('video-output').textContent = `Error: ${err.message}`;
    }
});

stopRecordingBtn.addEventListener('click', () => {
    if (mediaRecorder && mediaRecorder.state !== 'inactive') {
        mediaRecorder.stop();
        startRecordingBtn.disabled = false;
        stopRecordingBtn.disabled = true;
    }
});

sendVideoBtn.addEventListener('click', () => {
    const email = videoEmailInput.value;
    const output = el('video-output');

    if (!email || !recordedVideoBlob) {
        output.textContent = 'Please record a video and enter an email.';
        return;
    }
    
    output.textContent = 'Preparing video for email... This may take a moment.';
    sendVideoBtn.disabled = true;

    const reader = new FileReader();
    reader.onloadend = function() {
        const base64data = reader.result;
        
        // IMPORTANT: You need a NEW template in EmailJS for videos
        // This template must accept 'to_email' and 'video_attachment' variables
        const templateParams = {
            to_email: email,
            video_attachment: base64data.split(',')[1], // Send only the base64 part
            file_name: 'recorded_video.webm' // Optional: if your template uses a file name
        };

        // IMPORTANT: Replace 'YOUR_VIDEO_TEMPLATE_ID' with the new template ID
        emailjs.send('YOUR_SERVICE_ID', 'YOUR_VIDEO_TEMPLATE_ID', templateParams)
            .then(res => {
                output.textContent = `Success! Video sent to ${email}.`;
                sendVideoBtn.disabled = false;
            }, err => {
                output.innerHTML = `<span class="warning-text">Error: ${JSON.stringify(err)}</span>. Your video might be too large.`;
                sendVideoBtn.disabled = false;
            });
    };
    
    reader.onerror = function() {
        output.innerHTML = `<span class="warning-text">Error reading video file.</span>`;
        sendVideoBtn.disabled = false;
    };

    reader.readAsDataURL(recordedVideoBlob);
});


// --- MODULE 3: IP & GEOLOCATION ---
el('get-ip-btn').addEventListener('click', async () => {
    const output = el('location-output');
    output.textContent = 'Fetching IP...';
    try {
        const ipRes = await fetch('https://api.ipify.org?format=json');
        const ipData = await ipRes.json();
        output.textContent = `IP: ${ipData.ip}. Fetching location...`;
        const locRes = await fetch(`https://ipapi.co/${ipData.ip}/json/`);
        const locData = await locRes.json();
        output.innerHTML = `Your IP is <b>${locData.ip}</b> and your location is <b>${locData.city}, ${locData.region}, ${locData.country_name}</b>.`;
    } catch (error) {
        output.textContent = 'Could not fetch IP information.';
    }
});

el('get-geo-btn').addEventListener('click', () => {
    const output = el('location-output');
    if (!navigator.geolocation) {
        output.textContent = 'Geolocation is not supported.';
        return;
    }
    output.textContent = 'Requesting location...';
    navigator.geolocation.getCurrentPosition(
        pos => {
            output.textContent = `Lat: ${pos.coords.latitude.toFixed(4)}, Lon: ${pos.coords.longitude.toFixed(4)}`;
        },
        () => output.textContent = 'Location access denied.'
    );
});

// --- MODULE 4: MESSAGING ---
el('send-whatsapp-btn').addEventListener('click', () => {
    const phone = el('whatsapp-number').value.replace(/\D/g, '');
    const message = el('whatsapp-msg').value;
    if (!phone || !message) {
        el('messaging-output').textContent = 'Please provide a number and message.';
        return;
    }
    window.open(`https://wa.me/${phone}?text=${encodeURIComponent(message)}`, '_blank');
});

el('send-sms-btn').addEventListener('click', async () => {
    const output = el('messaging-output');
    output.textContent = 'Attempting to send SMS...';

    // --- WARNING: INSECURE IMPLEMENTATION ---
    const accountSid = 'YOUR_TWILIO_ACCOUNT_SID'; // <-- REPLACE
    const authToken = 'YOUR_TWILIO_AUTH_TOKEN';   // <-- REPLACE

    const to = el('sms-to').value;
    const from = el('sms-from').value;
    const body = el('sms-msg').value;

    if (!accountSid.startsWith('AC') || !authToken) {
        output.innerHTML = `<span class="warning-text">Please replace placeholder Twilio credentials in the code.</span>`;
        return;
    }

    const endpoint = `https://api.twilio.com/2010-04-01/Accounts/${accountSid}/Messages.json`;
    
    try {
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'Authorization': 'Basic ' + btoa(`${accountSid}:${authToken}`)
            },
            body: new URLSearchParams({ 'To': to, 'From': from, 'Body': body })
        });
        const data = await response.json();
        if (response.ok) {
            output.textContent = `SMS sent successfully! SID: ${data.sid}`;
        } else {
            output.innerHTML = `<span class="warning-text">Error ${data.code}: ${data.message}</span>`;
        }
    } catch (error) {
        output.innerHTML = `<span class="warning-text">Request Failed:</span> Twilio's API does not support direct browser calls for security reasons (CORS policy). This code demonstrates the structure, but requires a backend to function.`;
    }
});


// --- MODULE 5: GOOGLE MAPS ---
function initMaps() {
    // Live Map
    liveMap = new google.maps.Map(el('live-map'), { center: currentUserPosition, zoom: 15, disableDefaultUI: true });
    liveMarker = new google.maps.Marker({ map: liveMap, position: currentUserPosition });

    if (navigator.geolocation) {
        navigator.geolocation.watchPosition(pos => {
            currentUserPosition = { lat: pos.coords.latitude, lng: pos.coords.longitude };
            liveMap.setCenter(currentUserPosition);
            liveMarker.setPosition(currentUserPosition);
        }, () => alert('Location access denied. Maps will use the default location (Jaipur).'));
    }
}

function openNewTab() {
      const url = "http://localhost:8502/"; // Change this to your desired URL
      window.open(url, "_blank");
    }