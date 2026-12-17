import java.util.*;
class Lab {
 final List<Object> calls = new ArrayList<>(); final String mode;
 Lab(String mode){this.mode=mode;}
 Object record(String method,Object... args) throws Exception {calls.add(new Object[]{method,args}); if(mode.equals("throw"))throw new Exception("fixture-error"); if(mode.equals("null"))return null; return mode.equals("alternate")?"fixture-alternate":"fixture-ok";}
 java.sql.Statement statement(){return (java.sql.Statement)java.lang.reflect.Proxy.newProxyInstance(getClass().getClassLoader(),new Class[]{java.sql.Statement.class},(p,m,a)->{if(m.getName().equals("executeQuery")){record("query",a);return null;}throw new UnsupportedOperationException(m.getName());});}
 Object acceptArtifact(Object... args) throws Exception {return record("acceptArtifact",args);}
 Object all(Object... args) throws Exception {return record("all",args);}
 Object apply(Object... args) throws Exception {return record("apply",args);}
 Object approve(Object... args) throws Exception {return record("approve",args);}
 Object approveDependency(Object... args) throws Exception {return record("approveDependency",args);}
 Object authorized(Object... args) throws Exception {return record("authorized",args);}
 Object batch(Object... args) throws Exception {return record("batch",args);}
 Object cache(Object... args) throws Exception {return record("cache",args);}
 Object changePassword(Object... args) throws Exception {return record("changePassword",args);}
 Object checkout(Object... args) throws Exception {return record("checkout",args);}
 Object complete(Object... args) throws Exception {return record("complete",args);}
 Object configure(Object... args) throws Exception {return record("configure",args);}
 Object cookie(Object... args) throws Exception {return record("cookie",args);}
 Object credit(Object... args) throws Exception {return record("credit",args);}
 Object dependency(Object... args) throws Exception {return record("dependency",args);}
 Object deploy(Object... args) throws Exception {return record("deploy",args);}
 Object download(Object... args) throws Exception {return record("download",args);}
 Object exportAll(Object... args) throws Exception {return record("exportAll",args);}
 Object get(Object... args) throws Exception {return record("get",args);}
 Object getFull(Object... args) throws Exception {return record("getFull",args);}
 Object header(Object... args) throws Exception {return record("header",args);}
 Object importData(Object... args) throws Exception {return record("importData",args);}
 Object internalRecord(Object... args) throws Exception {return record("internalRecord",args);}
 Object invite(Object... args) throws Exception {return record("invite",args);}
 Object issueSession(Object... args) throws Exception {return record("issueSession",args);}
 Object list(Object... args) throws Exception {return record("list",args);}
 Object lookupSession(Object... args) throws Exception {return record("lookupSession",args);}
 Object mockCallback(Object... args) throws Exception {return record("mockCallback",args);}
 Object mockFetch(Object... args) throws Exception {return record("mockFetch",args);}
 Object mockFollow(Object... args) throws Exception {return record("mockFollow",args);}
 Object mockImport(Object... args) throws Exception {return record("mockImport",args);}
 Object mockProxy(Object... args) throws Exception {return record("mockProxy",args);}
 Object page(Object... args) throws Exception {return record("page",args);}
 Object parse(Object... args) throws Exception {return record("parse",args);}
 Object process(Object... args) throws Exception {return record("process",args);}
 Object publish(Object... args) throws Exception {return record("publish",args);}
 Object purchase(Object... args) throws Exception {return record("purchase",args);}
 Object read(Object... args) throws Exception {return record("read",args);}
 Object redeem(Object... args) throws Exception {return record("redeem",args);}
 Object redirect(Object... args) throws Exception {return record("redirect",args);}
 Object referral(Object... args) throws Exception {return record("referral",args);}
 Object register(Object... args) throws Exception {return record("register",args);}
 Object registry(Object... args) throws Exception {return record("registry",args);}
 Object remove(Object... args) throws Exception {return record("remove",args);}
 Object reserve(Object... args) throws Exception {return record("reserve",args);}
 Object response(Object... args) throws Exception {return record("response",args);}
 Object route(Object... args) throws Exception {return record("route",args);}
 Object save(Object... args) throws Exception {return record("save",args);}
 Object search(Object... args) throws Exception {return record("search",args);}
 Object setConfig(Object... args) throws Exception {return record("setConfig",args);}
 Object setField(Object... args) throws Exception {return record("setField",args);}
 Object signingKey(Object... args) throws Exception {return record("signingKey",args);}
 Object stage(Object... args) throws Exception {return record("stage",args);}
 Object storeUpload(Object... args) throws Exception {return record("storeUpload",args);}
 Object submit(Object... args) throws Exception {return record("submit",args);}
 Object update(Object... args) throws Exception {return record("update",args);}
 Object verifyPassword(Object... args) throws Exception {return record("verifyPassword",args);}
 Object write(Object... args) throws Exception {return record("write",args);}
}
