/** Exercise the offline navigator as a reader. Requires Node 22+, puppeteer-core and Chromium. */
import assert from "node:assert/strict";
import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import {pathToFileURL} from "node:url";

const puppeteer = await import(process.env.PUPPETEER_MODULE || "puppeteer-core");
const source = process.argv[2];
if (!source || !process.env.CHROME_BIN) throw Error("Supply the navigator HTML path and CHROME_BIN.");
const tmp = await fs.mkdtemp(path.join(os.tmpdir(), "trace-handovers-"));
const browser = await puppeteer.launch({executablePath:process.env.CHROME_BIN, headless:true,
  args:["--no-sandbox","--disable-dev-shm-usage","--disable-gpu","--single-process","--no-zygote"]});
const results = [];
try {
  const page = await browser.newPage();
  const problems = [], requests = [];
  page.on("pageerror", e=>problems.push(e.message));
  page.on("request", r=>{if (/^https?:/i.test(r.url())) requests.push(r.url());});
  await page.setViewport({width:1280,height:850,deviceScaleFactor:1});
  await page.goto(pathToFileURL(path.resolve(source)).href);
  const pick = (id,v)=>page.select("#"+id,v);
  const click = id=>page.click("#"+id);
  const value = id=>page.$eval("#"+id,el=>el.value);
  const preview = ()=>page.$eval("#preview",el=>el.textContent);
  const note = (id,content)=>page.$eval("#"+id,(el,val)=>{
    el.value=val;el.dispatchEvent(new Event("input",{bubbles:true}));
  },content);
  const connect = async (name,act)=>{await act();results.push(name);};
  await connect("Example opens at the ambiguous report with a possible short check",async()=>{
    assert.match(await preview(),/couldn.t finish the first round/i);
    assert.match(await preview(),/pieces alone/);
    assert.match(await preview(),/no contact until next month/i);
  });
  if (process.env.NAVIGATOR_SCREENSHOT) await page.screenshot({path:process.env.NAVIGATOR_SCREENSHOT});
  await connect("Unrelated blank case contains none of the example's names or proposed acts",async()=>{
    await click("own");
    for(const id of ["aim","holder","trial","limits","untried","worked","obstacle","unclear","terms","evidence"]) assert.equal(await value(id),"");
    assert.doesNotMatch(await preview(),/Ivo|Rae|texture/);
    await click("next");assert.match(await page.$eval("#caseTitle",e=>e.textContent),/Turn 1/);
  });
  await connect("Different case can express several useful futures and real expiry",async()=>{
    await note("aim","Sal wants future seed borrowers to find the variety they chose.");
    await pick("wish","chosen");
    await note("trial","A borrower tried the catalogue card on the seed cabinet at noon.");
    await note("limits","Sal is resting. No calls this week. The key holder leaves at 17:00.");
    await note("untried","Keep the cards with the packets if someone agrees.");
    await note("worked","Keep the legible card and offer a different drawer to a new borrower.");
    await note("obstacle","Replace the faded card and invite a new borrower to find the matching drawer.");
    await note("unclear","Offer to check the key and then the packet label separately.");
    await note("holder","Jo can prepare a replacement label. The borrower can leave at any point.");
    await pick("outcome","unclear");await note("evidence","Noon, the borrower wrote that the drawer could not be used.");
    assert.match(await preview(),/key and then the packet label/);assert.match(await preview(),/support.*still open/i);
  });
  await connect("An observed problem changes the move only after a source is entered",async()=>{
    await pick("outcome","obstacle");
    assert.equal(await value("evidence"),"");assert.match(await preview(),/No usable result yet/);
    await note("evidence","The borrower showed Jo the open drawer and the faded label.");
    assert.match(await preview(),/Replace the faded card/);assert.doesNotMatch(await preview(),/Next · The named holder can/);
  });
  await connect("Named holder and terms are both needed for an agreed proposal",async()=>{
    await pick("support","agreed");assert.doesNotMatch(await preview(),/Next · The named holder can/);
    await note("terms","Jo accepted one replacement before 17:00. A retest still needs a willing borrower.");
    await pick("support","agreed");assert.match(await preview(),/Next · The named holder can/);
  });
  await connect("A material change cancels a previous scope",async()=>{
    await note("obstacle","Replace the faded card on the practice copy and offer a fresh trial.");
    assert.equal(await value("support"),"open");assert.equal(await value("terms"),"");
  });
  await connect("Rest leaves separately covered help available",async()=>{
    await pick("wish","rest");await note("terms","Jo agreed to make one card today without contacting Sal.");
    await pick("support","agreed");assert.match(await preview(),/The person can rest/);
    assert.match(await preview(),/No calls this week/);
  });
  await connect("A new turn retains the earlier report while the new turn needs its own evidence and terms",async()=>{
    const oldCount=await page.$$eval("#past .past",items=>items.length);await click("next");
    assert.equal(await page.$$eval("#past .past",items=>items.length),oldCount+1);
    assert.equal(await value("evidence"),"");assert.equal(await value("support"),"open");
    const earlier=await page.$$eval("#past .past",items=>items.at(-1).textContent);
    assert.match(earlier,/showed Jo the open drawer/);assert.match(earlier,/Contingencies recorded/);
    assert.match(earlier,/different drawer/);
    await pick("outcome","worked");await note("evidence","Friday, a new borrower matched the card to the drawer unaided.");
    assert.match(await preview(),/Keep the legible card/);
    assert.doesNotMatch(earlier,/Friday, a new borrower/);
  });
  await connect("A supporter can withdraw after a successful trial and their refusal survives handover",async()=>{
    await note("terms","Jo declined the second afternoon.");await pick("support","closed");
    assert.match(await preview(),/Worked under the trial conditions/);assert.match(await preview(),/holder's route is closed/);
    await click("next");assert.equal(await value("support"),"closed");assert.match(await value("terms"),/declined/);
  });
  await connect("Setting an aim aside retires that route and keeps the observed refusal and open duties",async()=>{
    await pick("wish","ended");assert.match(await preview(),/Close this route/);assert.match(await preview(),/Declined, withdrawn or expired/);
  });
  await connect("Changing case keeps drafts and histories separate; user input remains text",async()=>{
    await note("limits","Original boundary. <em>Literal note</em>.");
    await click("example");assert.match(await preview(),/Ivo/);assert.doesNotMatch(await preview(),/borrower|Literal note/);
    await click("own");assert.match(await preview(),/<em>Literal note<\/em>/);assert.equal(await page.$("#preview em"),null);
  });
  await connect("Download contains earlier observations, conditional moves and the named case",async()=>{
    const cdp=await page.createCDPSession();
    await cdp.send("Browser.setDownloadBehavior",{behavior:"allow",downloadPath:tmp});
    const edition = (await page.title()).match(/^TRACE Navigator · (\d+\.\d+\.\d+)$/);
    assert.ok(edition, "The navigator identifies its edition");
    const file = path.join(tmp, "TRACE-" + edition[1] + "-handover.txt");
    async function getDownload() {
      await click("download");
      for(let attempt=0;attempt<30;attempt++){
        try {const saved=await fs.readFile(file,"utf8");if(saved)return saved;} catch {}
        await new Promise(r=>setTimeout(r,100));
      }
      throw Error("No readable download");
    }
    assert.equal(await value("share"),"current");
    const current=await getDownload();
    assert.doesNotMatch(current,/showed Jo the open drawer|Friday, a new borrower/);
    assert.match(current,/Close this route/);
    await fs.unlink(file);
    await pick("share","history");
    const saved=await getDownload();
    for(const text of ["My own case","Turn 1","Turn 2","Turn 3","faded label","Friday, a new borrower","Contingencies recorded","Jo declined","Close this route"]) assert.ok(saved.includes(text),text);
    assert.doesNotMatch(saved,/Ivo|Rae/);
  });
  await connect("A new holder does not inherit the previous person's refusal or terms",async()=>{
    await note("holder","A different keeper, Mo, might take a single turn.");
    assert.equal(await value("support"),"open");assert.equal(await value("terms"),"");
    assert.ok(await page.$$eval("#past .past",items=>items.some(el=>el.textContent.includes("Jo declined"))));
    assert.equal(await value("share"),"current");
  });
  await connect("A report stays with the attempt it actually describes when the trial changes",async()=>{
    await click("example");await note("trial","A different group tested the written rules in another hall.");
    assert.equal(await value("outcome"),"untried");assert.equal(await value("evidence"),"");
    assert.doesNotMatch(await preview(),/couldn.t finish the first round/i);
    assert.match(await page.$eval("#past .past",el=>el.textContent),/couldn.t finish the first round/i);
  });
  await connect("An observation with no identified attempt cannot become a completed result",async()=>{
    await note("trial","");await pick("outcome","worked");await note("evidence","A witness reported one success.");
    assert.match(await preview(),/No usable result yet/);
    assert.match(await preview(),/Describe the attempt/);
  });
  await connect("Mobile layout fits without horizontal scrolling and no network request is needed",async()=>{
    await page.setViewport({width:375,height:812,deviceScaleFactor:1});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    assert.deepEqual(requests,[]);assert.deepEqual(problems,[]);
  });
  console.log(JSON.stringify({browser:await browser.version(),passed:results.length,checks:results},null,2));
} finally {
  await browser.close();
  await fs.rm(tmp,{recursive:true,force:true});
}
