// Signed: av_grogu - domain run 2026-12-27. Commission a virtual light over a simulated IP network, real crypto.
// npm i @matter/main@0.18.2 @matter/nodejs@0.18.2 ; node <file>.mjs 20202021 (exit 0) ; any other code must exit 1 (about 25 s)
import "@matter/nodejs";
import { Environment, Network, NetworkSimulator, Crypto, Seconds, ServerNode, Logger, StorageService, MemoryStorageDriver } from "@matter/main";
import { OnOffLightDevice } from "@matter/main/devices/on-off-light";
import { OnOffClient } from "@matter/main/behaviors/on-off";
import { BasicInformationClient } from "@matter/main/behaviors/basic-information";
import { FabricId } from "@matter/main/types";
import { MockStorageService, Entropy } from "@matter/general";
const attempt = Number(process.argv[2]);
const sim = new NetworkSimulator();
function env(name, idx){ const e=new Environment(name); const cr=Environment.default.get(Crypto); e.set(Crypto,cr); e.set(Entropy,cr); e.set(Network, sim.addHost(idx)); const m={}; new MockStorageService(e,()=>new MemoryStorageDriver(m)); return e; }
const de=env("device",1), ce=env("ctl",2);
console.log("WALK crypto:", de.get(Crypto).constructor.name, "/", ce.get(Crypto).constructor.name, "| network:", de.get(Network).constructor.name);
const device=new ServerNode({id:"light",environment:de,commissioning:{passcode:20202021,discriminator:3840},basicInformation:{vendorName:"walk",productName:"virtual light",vendorId:0xfff1,productId:0x8000}});
const l=await device.add(OnOffLightDevice,{id:"l1"}); await device.start();
const ctl=new ServerNode({id:"ctl",environment:ce,commissioning:{enabled:false},controller:{adminFabricId:FabricId(1),adminFabricLabel:"walk"}}); await ctl.start();
console.log("WALK before: commissioned =",device.state.commissioning.commissioned,"light =",l.state.onOff.onOff);
const t=Date.now(); let rc=0;
try{ const peer=await ctl.peers.commission({passcode:attempt,discriminator:3840,timeout:Seconds(25)});
 console.log("WALK commissioned in",Date.now()-t,"ms; device says",device.state.commissioning.commissioned,"fabrics",Object.keys(device.state.commissioning.fabrics).length);
 const ep=[...peer.endpoints].find(e=>e.number===1);
 console.log("WALK endpoint 1 type:",ep.type.name,"| spec version 0x"+peer.stateOf(BasicInformationClient).specificationVersion?.toString(16));
 await ep.commandsOf(OnOffClient).on(); console.log("WALK after On: device light =",l.state.onOff.onOff);
 await ep.commandsOf(OnOffClient).off(); console.log("WALK after Off: device light =",l.state.onOff.onOff);
}catch(e){rc=1;console.log("WALK FAILED after",Date.now()-t,"ms:",e.constructor.name,e.message,"| device commissioned =",device.state.commissioning.commissioned)}
process.exit(rc);
