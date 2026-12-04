// Public project key only. Leave empty to disable all Vorrun browser requests.
// Never place a server token or API secret here.
export const projectKey = "";

export async function getArcadeControl(key, request=fetch) {
  if (!/^tu_[0-9a-f]{32}$/.test(key)) return {configured:false, open:true};
  try {
    const url=new URL("https://vorrun.com/api/v1/controls");
    url.searchParams.set("projectKey",key);
    const response=await request(url,{credentials:"omit",redirect:"error",signal:AbortSignal.timeout(4000)});
    if (!response.ok) return {configured:true, open:true};
    const data=await response.json();
    return {configured:true,open:data?.values?.eggengine_arcade_open!==false};
  } catch {
    // The arcade stays playable when the provider is slow or unavailable.
    return {configured:true,open:true};
  }
}
