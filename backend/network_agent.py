"""Shared synthetic addresses are links, not evidence of common ownership."""
from collections import defaultdict
import networkx as nx


def analyze_network(rows):
    groups = defaultdict(list)
    for row in rows:
        address = row.get('address')
        if isinstance(address, str) and address.strip():
            groups[address.strip().casefold()].append(row['id'])
    graph = nx.Graph()
    graph.add_nodes_from((('provider', r['id']) for r in rows))
    clusters = []
    for address, ids in sorted(groups.items()):
        if len(ids) < 2:
            continue
        label = f'Address cluster {len(clusters)+1}'
        node = ('address', label)
        graph.add_edges_from((node, ('provider', i)) for i in sorted(ids))
        clusters.append({'id': label, 'providers': sorted(ids)})
    return {'clusters': clusters, 'shared_address_groups': len(clusters),
            'linked_providers': sum(len(c['providers']) for c in clusters),
            'largest_component': max((len(c) for c in nx.connected_components(graph)), default=0),
            'limitations': 'Exact normalized synthetic address matches only; no ownership or fraud inference.'}
