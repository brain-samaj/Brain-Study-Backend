import api from "@/lib/api";

export const getMaterials=async()=>{
    const res=await api.get("/materials");
    return res.data;
}

export const uploadMaterial=async(data:any)=>{
    const res=await api.post("/materials",data);
    return res.data;
}
