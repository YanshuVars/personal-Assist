/**
 * Backend API client.
 * All calls to the FastAPI backend go through this module.
 */

const API_URL = process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000";

/**
 * Make an authenticated API call to the backend.
 * Automatically attaches the Firebase ID token.
 */
async function apiCall(endpoint, options = {}) {
    const { auth } = await import("./firebase");

    const user = auth.currentUser;
    let token = "";
    if (user) {
        token = await user.getIdToken();
    }

    const response = await fetch(`${API_URL}${endpoint}`, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
            ...options.headers,
        },
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({ message: "Request failed" }));
        throw new Error(error.detail || error.message || "Request failed");
    }

    return response.json();
}

// ========== PROFILES ==========

export async function createProfile(profileData) {
    return apiCall("/api/profiles/onboarding", {
        method: "POST",
        body: JSON.stringify(profileData),
    });
}

export async function getProfiles() {
    return apiCall("/api/profiles");
}

export async function updateProfile(profileId, data) {
    return apiCall(`/api/profiles/${profileId}`, {
        method: "PUT",
        body: JSON.stringify(data),
    });
}

export async function deleteProfile(profileId) {
    return apiCall(`/api/profiles/${profileId}`, {
        method: "DELETE",
    });
}

// ========== CHAT ==========

export async function sendChatMessage(profileId, message) {
    return apiCall("/api/chat", {
        method: "POST",
        body: JSON.stringify({ profile_id: profileId, message }),
    });
}

export async function getChatHistory(profileId, limit = 50) {
    return apiCall(`/api/chat/${profileId}/history?limit=${limit}`);
}

// ========== HEALTH LOGS ==========

export async function submitHealthLog(logData) {
    return apiCall("/api/logs", {
        method: "POST",
        body: JSON.stringify(logData),
    });
}

export async function updateHealthLog(logId, logData) {
    return apiCall(`/api/logs/${logId}`, {
        method: "PUT",
        body: JSON.stringify(logData),
    });
}

export async function getHealthLogs(profileId, limit = 30) {
    return apiCall(`/api/logs/${profileId}?limit=${limit}`);
}

// ========== DOCTOR SUMMARY ==========

export async function generateSummary(profileId, complaint = "") {
    return apiCall("/api/summary/generate", {
        method: "POST",
        body: JSON.stringify({ profile_id: profileId, current_complaint: complaint }),
    });
}

export async function getSummaryHistory(profileId) {
    return apiCall(`/api/summary/${profileId}/history`);
}

// ========== DOCTOR FINDER ==========

export async function findNearbyDoctors(specialty, lat, lng, radius = 5000) {
    return apiCall(
        `/api/doctors/nearby?specialty=${encodeURIComponent(specialty)}&lat=${lat}&lng=${lng}&radius=${radius}`
    );
}

// ========== LAB REPORTS ==========

export async function analyzeReport(profileId, file) {
    const { auth } = await import("./firebase");
    const user = auth.currentUser;
    const token = user ? await user.getIdToken() : "";

    const formData = new FormData();
    formData.append("file", file);
    formData.append("profile_id", profileId);

    const response = await fetch(`${API_URL}/api/reports/analyze`, {
        method: "POST",
        headers: {
            Authorization: `Bearer ${token}`,
        },
        body: formData,
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({ message: "Upload failed" }));
        throw new Error(error.detail || error.message || "Upload failed");
    }

    return response.json();
}
