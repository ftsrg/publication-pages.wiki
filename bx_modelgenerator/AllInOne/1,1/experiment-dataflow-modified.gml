Creator	"dslreasoner"
graph
[
	node
		[
			id	1
			graphics
			[
				w	173.8
				h	40
				type	"rectangle"
				fill	"#FF0000"
				fill2	"#FF0000"
				outline	"#000000"
			]
			LabelGraphics
			[
				text	"o1: InformationType"
				outline	"#000000"
				fill	"#FF0000"
				fontSize	16
				fontName	"Consolas"
				autoSizePolicy	"node_width"
				anchor	"t"
				borderDistance	0.0
			]
			LabelGraphics
			[
				text	"
	name = type_1
	"
				fontSize	14
				fontName	"Consolas"
				alignment	"left"
				anchor	"tl"
				borderDistance	6
			]
		]
	
	node
		[
			id	2
			graphics
			[
				w	173.8
				h	40
				type	"rectangle"
				fill	"#FFFFFF"
				fill2	"#FFFFFF"
				outline	"#000000"
			]
			LabelGraphics
			[
				text	"o2: InformationType"
				outline	"#000000"
				fill	"#FFFFFF"
				fontSize	16
				fontName	"Consolas"
				autoSizePolicy	"node_width"
				anchor	"t"
				borderDistance	0.0
			]
			LabelGraphics
			[
				text	"
	name = type_2
	"
				fontSize	14
				fontName	"Consolas"
				alignment	"left"
				anchor	"tl"
				borderDistance	6
			]
		]
	
	node
		[
			id	3
			graphics
			[
				w	115.50000000000001
				h	40
				type	"rectangle"
				fill	"#FF0000"
				fill2	"#FF0000"
				outline	"#000000"
			]
			LabelGraphics
			[
				text	"o3: Host"
				outline	"#000000"
				fill	"#FF0000"
				fontSize	16
				fontName	"Consolas"
				autoSizePolicy	"node_width"
				anchor	"t"
				borderDistance	0.0
			]
			LabelGraphics
			[
				text	"
	name = host_1
	"
				fontSize	14
				fontName	"Consolas"
				alignment	"left"
				anchor	"tl"
				borderDistance	6
			]
		]
	
	node
		[
			id	4
			graphics
			[
				w	115.50000000000001
				h	40
				type	"rectangle"
				fill	"#FFFFFF"
				fill2	"#FFFFFF"
				outline	"#000000"
			]
			LabelGraphics
			[
				text	"o4: Host"
				outline	"#000000"
				fill	"#FFFFFF"
				fontSize	16
				fontName	"Consolas"
				autoSizePolicy	"node_width"
				anchor	"t"
				borderDistance	0.0
			]
			LabelGraphics
			[
				text	"
	name = host_2
	"
				fontSize	14
				fontName	"Consolas"
				alignment	"left"
				anchor	"tl"
				borderDistance	6
			]
		]
	edge
	[
		source	1
		target	3
		graphics
		[
			style	"dashed"
			fill	"#FF0000"
			targetArrow	"standard"
		]
		LabelGraphics
		[
			text	"«del»dataflow"
			color	"#FF0000"
			fontSize	14
			fontName	"Consolas"
			configuration	"AutoFlippingLabel"
			model	"six_pos"
			position	"thead"
		]
	]
	edge
	[
		source	1
		target	4
		graphics
		[
			style	"dashed"
			fill	"#FF0000"
			targetArrow	"standard"
		]
		LabelGraphics
		[
			text	"«del»dataflow"
			color	"#FF0000"
			fontSize	14
			fontName	"Consolas"
			configuration	"AutoFlippingLabel"
			model	"six_pos"
			position	"thead"
		]
	]
	edge
	[
		source	2
		target	3
		graphics
		[
			style	"dashed"
			fill	"#FF0000"
			targetArrow	"standard"
		]
		LabelGraphics
		[
			text	"«del»dataflow"
			color	"#FF0000"
			fontSize	14
			fontName	"Consolas"
			configuration	"AutoFlippingLabel"
			model	"six_pos"
			position	"thead"
		]
	]
	edge
	[
		source	2
		target	4
		graphics
		[
			fill	"#000000"
			targetArrow	"standard"
		]
		LabelGraphics
		[
			text	"dataflow"
			color	"#000000"
			fontSize	14
			fontName	"Consolas"
			configuration	"AutoFlippingLabel"
			model	"six_pos"
			position	"thead"
		]
	]
]

