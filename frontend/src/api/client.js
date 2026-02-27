import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8888",
});

export const uploadFile = (file) => {
  const formData = new FormData();
  formData.append("file", file);
  return api.post("/upload", formData);
};

export const extractFields = (data) => {
  return api.post("/extract", data);
};

// export const rematchField = (field_name, new_value) => {
//   return api.post("/rematch", {
//     field_name,
//     new_value,
//   });
// };
