import {ChatOllama} from "@langchain/ollama";

const llm =new ChatOllama({
    model:"qwen3:0.6b"
})

async function invoke() {
    const res = await llm.invoke("你好，zyl")
    console.log(res.content)

}

invoke()