import axios from "axios";

const api = axios.create({
  baseURL: "http://127.0.0.1:8000/api",
});

export async function sendMessage(message, complaintId) {
  const { data } = await api.post("/copilot/chat", {
    message,
    complaint_id: complaintId,
  });
  return data;
}

export async function uploadDocument(file, complaintId) {
  const formData = new FormData();
  formData.append("file", file);

  const params = complaintId ? { complaint_id: complaintId } : {};

  const { data } = await api.post("/copilot/upload", formData, { params });
  return data;
}