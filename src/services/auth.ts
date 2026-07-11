import api from "@/lib/api";

export interface RegisterData{
    full_name:string;
    username:string;
    email:string;
    password:string;
}

export interface LoginData{
    email:string;
    password:string;
}

export async function register(data:RegisterData){
    const response=await api.post("/auth/register",data);

    if(response.data.access_token){
        localStorage.setItem("token",response.data.access_token);
    }

    return response.data;
}

export async function login(data:LoginData){
    const response=await api.post("/auth/login",data);

    if(response.data.access_token){
        localStorage.setItem("token",response.data.access_token);
    }

    return response.data;
}

export function logout(){
    localStorage.removeItem("token");
}

export function getToken(){
    return localStorage.getItem("token");
}
