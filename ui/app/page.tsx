"use client"

import { useState } from "react"

export default function Home(){

const [question,setQuestion]=useState("")
const [answer,setAnswer]=useState("")
const [citation,setCitation]=useState("")
const [confidence,setConfidence]=useState("")
const [history,setHistory]=useState<string[]>([])
// const [feedback,setFeedback]=useState("")

async function ask(){

const response=await fetch("http://127.0.0.1:8000/ask?question="+question+"&token=mentor123",{method:"POST"})

const data=await response.json()
  setAnswer(data.answer)
  setCitation(data.citation)
  setConfidence(data.confidence)
  setHistory((prev)=>[question,...prev].slice(0,5))
//   setFeedback("")

}
// function reindex(){alert("Knowledge Base Updated")}

const totalQueries=history.length
const avgLatency="1.2"

return(

<div className="p-10">
<div className="border p-4 mb-5">
<div>Total Queries:{totalQueries}</div>
<br/>
<div>Average Latency:{avgLatency}s</div>
<br/>
<div>Exports:1</div>
</div>


<h1 className="text-3xl">AI Knowledge Assistant</h1>
<br/>
<input value={question} onChange={(e)=>setQuestion(e.target.value)} placeholder="Ask Question" className="border p-2"/>
<br/>
<br/>

<button onClick={ask} className="border p-2">Ask</button>
<br/>
<br/>
<div>Answer:</div>
<div>{answer}</div>
<br/>
<div>Citation:</div>
<div>{citation}</div>
<br/>
<div>Confidence:</div>
<div>{confidence}%</div>
<br/>
<div>Recent Questions</div><br/>

{history.map((item,index)=>(<div key={index}>• {item}</div>))}
</div>

)

}