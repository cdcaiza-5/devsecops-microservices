import java.io.*;
import java.util.*;
class UnitSupport {
 interface Invoke { Object run(Lab lab) throws Exception; }
 static boolean failed=false;
 static void check(String id, Invoke fn,Object[] calls,Object result,Object log,boolean exc,String mode) {
  Lab lab=new Lab(mode); Object actual=null; boolean raised=false;
  PrintStream old=System.out; ByteArrayOutputStream buf=new ByteArrayOutputStream();
  try {System.setOut(new PrintStream(buf)); actual=fn.run(lab);} catch(Exception e){raised=true;} finally {System.setOut(old);}
  if(actual instanceof byte[]) actual=java.util.HexFormat.of().formatHex((byte[])actual);
  boolean resultOk="@range".equals(result)?actual instanceof Integer && (Integer)actual>=100000 && (Integer)actual<=999999:Objects.equals(actual,result);
  boolean ok=raised==exc && Arrays.deepEquals(lab.calls.toArray(),calls) && Objects.equals(buf.toString(),log==null?"":log+System.lineSeparator()) && resultOk;
  if(!ok)failed=true;
  System.out.println((ok?"PASS ":"FAIL ")+id+(ok?"":" result="+actual+" calls="+Arrays.deepToString(lab.calls.toArray())+" log="+buf+" raised="+raised));
 }
}
