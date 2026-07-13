import { useState } from "react"
import { useNavigate } from "react-router-dom";

export default function Login(){
    const [formdata,setFormdata]=useState({
        "username":"",
        "password":""
    })

     const navigate = useNavigate();

    function handleChange(e){
        setFormdata(
            {
                ...formdata,
                [e.target.name]:e.target.value
            }
        )
    }
    function handleSubmit(e){
        e.preventDefault();
        console.log(formdata);
        const formValue=new FormData();
        formValue.append('username',formdata.username)
        formValue.append('password',formdata.password)
        fetch("http://127.0.0.1:8000/v1/login",{
            method:'POST',
            body:formValue
        })
        .then(res=>res.json())
        .then(data=>{
            console.log(data)
            localStorage.setItem('token',data.access_token)
            navigate("/dashboard")
            
        })
    }
    return (
        <div>
            <form onSubmit={handleSubmit}> 
                <input type="text" name="username" placeholder="User Name" value={formdata.username} onChange={handleChange}/>
                <input type="password" name="password" placeholder="Password" value={formdata.password} onChange={handleChange}/>
                <input type="submit"/>
            </form>
        </div>
    )
}
