/** Stands in for plantuml.jar on a machine that has none: one SVG text per line of the source. */
public class StandIn {
  public static void main(String[] args) throws Exception {
    for (String argument : args) {
      if (argument.equals("-version")) {
        System.out.println("PlantUML version stand-in");
        return;
      }
    }
    String source = new String(System.in.readAllBytes(), "UTF-8");
    Thread.sleep(500);
    StringBuilder svg = new StringBuilder("<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"400\" height=\"200\">");
    int y = 20;
    for (String line : source.split("\n")) {
      String text = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;");
      svg.append("<text x=\"10\" y=\"").append(y).append("\" fill=\"#000000\">").append(text).append("</text>");
      y += 20;
    }
    System.out.print(svg.append("</svg>"));
  }
}
