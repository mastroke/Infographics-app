"""Built-in templates."""
from .registry import register_template

# Sample of built-in templates - all 100+ templates should be ported
# This is a representative sample showing the pattern

BUILT_IN_TEMPLATES = {
    'list-row-simple-horizontal-arrow': {
        'design': {
            'structure': {'type': 'list-row', 'gap': 0, 'zigzag': True},
            'title': 'default',
            'items': [{'type': 'horizontal-icon-arrow'}],
        },
    },
    'list-grid-badge-card': {
        'design': {
            'title': 'default',
            'structure': {'type': 'list-grid'},
            'items': [{'type': 'badge-card'}],
        },
    },
    'list-grid-candy-card-lite': {
        'design': {
            'title': 'default',
            'structure': {'type': 'list-grid'},
            'items': [{'type': 'candy-card-lite'}],
        },
    },
    'list-grid-ribbon-card': {
        'design': {
            'title': 'default',
            'structure': {'type': 'list-grid'},
            'items': [{'type': 'ribbon-card'}],
        },
    },
    'sequence-zigzag-steps-underline-text': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-zigzag-steps'},
            'items': [{'type': 'underline-text'}],
        },
    },
    'sequence-horizontal-zigzag-underline-text': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-horizontal-zigzag'},
            'items': [{'type': 'underline-text'}],
        },
    },
    'sequence-circular-simple': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-circular'},
            'items': [{'type': 'simple'}],
        },
    },
    'sequence-filter-mesh-simple': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-filter-mesh'},
            'items': [{'type': 'simple'}],
        },
    },
    'sequence-mountain-underline-text': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-mountain'},
            'items': [{'type': 'underline-text'}],
        },
    },
    'sequence-cylinders-3d-simple': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-cylinders-3d'},
            'items': [{'type': 'simple'}],
        },
    },
    'compare-binary-horizontal-simple-fold': {
        'design': {
            'title': 'default',
            'structure': {'type': 'compare-binary-horizontal'},
            'items': [{'type': 'simple'}],
        },
    },
    'compare-hierarchy-left-right-circle-node-pill-badge': {
        'design': {
            'structure': {
                'type': 'compare-hierarchy-left-right',
                'decoration': 'split-line',
                'surround': False,
                'groupGap': -20,
            },
            'title': 'default',
            'items': [{'type': 'circle-node', 'width': 240}, 'pill-badge'],
        },
        'themeConfig': {},
    },
    'quadrant-quarter-simple-card': {
        'design': {
            'title': 'default',
            'structure': {'type': 'quadrant'},
            'items': [{'type': 'simple-item'}],
        },
    },
    'quadrant-quarter-circular': {
        'design': {
            'title': 'default',
            'structure': {'type': 'quadrant'},
            'items': [{'type': 'circular-progress'}],
        },
    },
    'list-sector-plain-text': {
        'design': {
            'title': 'default',
            'structure': {'type': 'list-sector'},
            'items': [{'type': 'plain-text'}],
        },
    },
    'sequence-roadmap-vertical-simple': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-roadmap-vertical'},
            'items': [{'type': 'simple'}],
        },
    },
    'sequence-zigzag-pucks-3d-simple': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-zigzag-pucks-3d'},
            'items': [{'type': 'simple'}],
        },
    },
    'sequence-ascending-stairs-3d-underline-text': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-ascending-stairs-3d'},
            'items': [{'type': 'underline-text'}],
        },
    },
    'compare-binary-horizontal-badge-card-arrow': {
        'design': {
            'title': 'default',
            'structure': {'type': 'compare-binary-horizontal'},
            'items': [{'type': 'badge-card'}],
        },
    },
    'compare-binary-horizontal-underline-text-vs': {
        'design': {
            'title': 'default',
            'structure': {'type': 'compare-binary-horizontal'},
            'items': [{'type': 'underline-text'}],
        },
    },
    'hierarchy-tree-tech-style-capsule-item': {
        'design': {
            'title': 'default',
            'structure': {'type': 'hierarchy-tree'},
            'items': [{'type': 'capsule-item'}],
        },
    },
    'hierarchy-tree-curved-line-rounded-rect-node': {
        'design': {
            'title': 'default',
            'structure': {'type': 'hierarchy-tree'},
            'items': [{'type': 'rounded-rect-node'}],
        },
    },
    'hierarchy-tree-tech-style-badge-card': {
        'design': {
            'title': 'default',
            'structure': {'type': 'hierarchy-tree'},
            'items': [{'type': 'badge-card'}],
        },
    },
    'chart-column-simple': {
        'design': {
            'title': 'default',
            'structure': {'type': 'chart-column'},
            'items': [{'type': 'simple', 'showIcon': False, 'usePaletteColor': True}],
        },
    },
    'sequence-ascending-steps': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-ascending-steps'},
            'items': [{'type': 'simple'}],
        },
    },
    'compare-swot': {
        'design': {
            'title': 'default',
            'structure': {'type': 'compare-swot'},
            'items': [{'type': 'simple'}],
        },
    },
    'sequence-color-snake-steps-horizontal-icon-line': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-color-snake-steps'},
            'items': [{'type': 'horizontal-icon-line'}],
        },
    },
    'sequence-pyramid-simple': {
        'design': {
            'title': 'default',
            'structure': {'type': 'sequence-pyramid'},
            'items': [{'type': 'simple'}],
        },
    },
}


def register_built_in_templates():
    """Register all built-in templates."""
    for name, template in BUILT_IN_TEMPLATES.items():
        register_template(name, template)


# Auto-register on import
register_built_in_templates()

