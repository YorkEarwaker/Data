from rdflib import Namespace

n = Namespace("http://anthropogenicglobalwarming.org/people/")

n['citizen%45scientist'] # == rdflib.term.URIRef("http://anthropogenicglobalwarming.org/people/citizen-scientist")
n['citizen%45communications%45officer'] # == rdflib.term.URIRef("http://anthropogenicglobalwarming.org/people/citizen-communications-officer")
n['citizen%45developer'] # == rdflib.term.URIRef("http://anthropogenicglobalwarming.org/people/citizen-developer")
n['citizen%45architect'] # == rdflib.term.URIRef("http://anthropogenicglobalwarming.org/people/citizen-architect")

#######
# wip

from rdflib import Graph, URIRef
from rdflib.namespace import RDF, FOAF

g = Graph()

g.add((n, RDF.type, FOAF.Person))

#g.bind("agw", n)

#for URIRef in n:
    #g.add((uri_ref, RDF.type, FOAF.Person))
#    print(URIRef)

#for r in g.triples((None, None, None)):
#    print(r)

# print(g[:])
# same as 
# print(iter(g))