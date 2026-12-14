"""Optional XQuery 3.1 adapter for fixed, reviewed queries only."""
from lxml import etree
from .core import parse

QUERIES = {
    "component-texts": 'for $c in /Layout/* return <component>{string($c/@text)}</component>',
    "component-count": 'count(/Layout/*)',
}


def run_xquery(data, query_name):
    if query_name not in QUERIES:
        raise ValueError("Unknown reviewed query")
    root = parse(data)
    try:
        from saxonche import PySaxonProcessor
    except ImportError as error:
        raise RuntimeError("Install cryopg-xml-layout[xquery]") from error
    with PySaxonProcessor(license=False) as processor:
        node = processor.parse_xml(xml_text=etree.tostring(root, encoding="unicode", with_tail=False))
        query = processor.new_xquery_processor()
        query.set_context(xdm_item=node)
        query.set_query_content(QUERIES[query_name])
        return query.run_query_to_string()
