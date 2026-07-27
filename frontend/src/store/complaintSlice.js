import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  complaint: null,
  messages: [
    {
      role: "assistant",
      content:
        "Ready to process new complaints. You can paste the raw email from the customer, or upload a PDF of the complaint report. I will extract the data and run the initial risk assessment.",
    },
  ],
  isProcessing: false,
};

const complaintSlice = createSlice({
  name: "complaint",
  initialState,
  reducers: {
    setComplaint(state, action) {
      state.complaint = action.payload;
    },
    addMessage(state, action) {
      state.messages.push(action.payload);
    },
    setProcessing(state, action) {
      state.isProcessing = action.payload;
    },
    resetComplaint(state) {
      state.complaint = null;
      state.messages = initialState.messages;
    },
  },
});

export const { setComplaint, addMessage, setProcessing, resetComplaint } =
  complaintSlice.actions;
export default complaintSlice.reducer;