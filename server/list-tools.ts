import 'dotenv/config';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';
const token=process.env.SWIGGY_ACCESS_TOKEN;
if(!token){console.error('Set SWIGGY_ACCESS_TOKEN after completing Swiggy OAuth.');process.exit(1);}
const transport=new StreamableHTTPClientTransport(new URL('https://mcp.swiggy.com/food'),{requestInit:{headers:{Authorization:`Bearer ${token}`}}});
const client=new Client({name:'swiggysquad-tools-list',version:'1.0.0'});
try{await client.connect(transport);const {tools}=await client.listTools();for(const tool of tools)console.log(`${tool.name}\n${JSON.stringify(tool.inputSchema,null,2)}\n`);}finally{await client.close();}
