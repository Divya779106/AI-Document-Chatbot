
import { useState } from "react";
import api from "./services/api";

import {
  Box,
  Typography,
  TextField,
  Button,
  Paper,
} from "@mui/material";

function App() {
  const [question, setQuestion] = useState("");
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadMessage, setUploadMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [answer, setAnswer] = useState("");
  const [chatLoading, setChatLoading] = useState(false);

  // Select PDF
  const handleFileChange = (event) => {
    setSelectedFile(event.target.files[0]);
    setUploadMessage("");
    setAnswer("");
  };

  // Upload PDF
  const handleUpload = async () => {
    if (!selectedFile) {
      setUploadMessage("Please select a PDF first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", selectedFile);

    try {
      setLoading(true);
      setUploadMessage("Uploading PDF...");

      const response = await api.post("/upload-pdf", formData);

      setUploadMessage(
        response.data.message || "PDF uploaded successfully!"
      );
    } catch (error) {
      console.error("Upload error:", error);

      setUploadMessage(
        error.response?.data?.detail || "PDF upload failed."
      );
    } finally {
      setLoading(false);
    }
  };

  // Ask question
  const handleAskQuestion = async () => {
    if (!question.trim()) {
      setAnswer("Please enter a question.");
      return;
    }

    try {
      setChatLoading(true);
      setAnswer("Thinking...");

      const response = await api.post("/chat", {
        question: question,
      });

      setAnswer(response.data.answer);
    } catch (error) {
      console.error("Chat error:", error);

      setAnswer(
        error.response?.data?.detail || "Failed to get an answer."
      );
    } finally {
      setChatLoading(false);
    }
  };

  return (
    <Box
      sx={{
        minHeight: "100vh",
        backgroundColor: "#f4f6f8",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        padding: 3,
      }}
    >
      <Paper
        elevation={3}
        sx={{
          width: "100%",
          maxWidth: 700,
          padding: 4,
          borderRadius: 3,
        }}
      >
        <Typography variant="h4" fontWeight="bold" gutterBottom>
          AI Document Chatbot
        </Typography>

        <Typography color="text.secondary" sx={{ mb: 3 }}>
          Upload your PDF and ask questions about its content.
        </Typography>

        <Button variant="contained" component="label">
          Choose PDF
          <input
            type="file"
            accept=".pdf,application/pdf"
            hidden
            onChange={handleFileChange}
          />
        </Button>

        {selectedFile && (
          <Typography sx={{ mt: 1 }}>
            Selected: {selectedFile.name}
          </Typography>
        )}

        <Button
          variant="contained"
          fullWidth
          sx={{ mt: 2 }}
          onClick={handleUpload}
          disabled={loading}
        >
          {loading ? "Uploading..." : "Upload PDF"}
        </Button>

        {uploadMessage && (
          <Typography sx={{ mt: 2 }}>
            {uploadMessage}
          </Typography>
        )}

        <TextField
          fullWidth
          label="Ask a question about your document"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          sx={{ mt: 3, mb: 2 }}
        />

        <Button
          variant="contained"
          fullWidth
          onClick={handleAskQuestion}
          disabled={chatLoading}
        >
          {chatLoading ? "Thinking..." : "Send Question"}
        </Button>

        {answer && (
          <Paper
            elevation={1}
            sx={{
              mt: 3,
              p: 2,
              backgroundColor: "#f4f6f8",
            }}
          >
            <Typography variant="h6">
              AI Answer
            </Typography>

            <Typography sx={{ mt: 1, whiteSpace: "pre-wrap" }}>
              {answer}
            </Typography>
          </Paper>
        )}
      </Paper>
    </Box>
  );
}

export default App;
