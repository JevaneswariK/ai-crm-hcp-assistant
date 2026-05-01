import { createSlice } from "@reduxjs/toolkit";

const now = new Date();

const interactionSlice = createSlice({
  name: "interaction",
  initialState: {
  hcp_name: "",
  interaction_type: "",
  products: "",
  sentiment: "",
  materials: "",
  date: "",
  time: "",
},
  reducers: {
    updateInteraction: (state, action) => {
      return { ...state, ...action.payload };
    },
  },
});

export const { updateInteraction } = interactionSlice.actions;
export default interactionSlice.reducer;