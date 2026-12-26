---
title: >-
  Social Landscape Assessment Before Natural Regeneration: Stakeholders, Rights,
  FPIC
type: article
tags:
  - article
  - biology
  - forest-restoration
  - natural-regeneration
  - stakeholder-analysis
section: Sinh học
folder: >-
  Sinh học / Assisted Natural Regeneration Practitioner Training Course 2026 /
  Week 3 Conducting baseline site and landscape assessments
vaultPath: >-
  Projects/Portfolio Website/Bài viết/Sinh học/BV - Lesson 6 Conducting
  assessments of the social landscape (EN).md
url: /en/blog/conducting-assessments-of-the-social-landscape/
topic: biology
updated: '2026-12-26'
date: '2026-12-26'
status: draft
lang: en
translationUrl: /blog/conducting-assessments-of-the-social-landscape/
translationTitle: >-
  Đánh giá cảnh quan xã hội trước khi khoanh nuôi: các bên liên quan, quyền và
  FPIC
description: >-
  A 5-step social landscape assessment for ANR: stakeholder analysis, tenure
  maps, participatory mapping, FPIC and field ethics, with Python network code.
isIndex: false
---
A social landscape assessment for assisted natural regeneration (ANR) is the systematic collection of information about the people around a site you plan to protect for regrowth: who holds rights, who uses which resources and where, under what rules, and who is connected to whom. It matters because three of the five barriers to regeneration listed by Shono et al. (2007) are human behavior: fire, grazing and logging. The 2026 ANR training materials split the assessment into 4 components (tenure and rights; institutions and rules; participation, inclusion and benefits; social networks) and 5 methods (PRA, focus groups, household surveys, key informant interviews, social network mapping) (Wilson et al., 2026). This article is written for forestry students, protected-area staff and people running forest restoration projects. You will get a 5-step workflow, a table of social baseline indicators, an FPIC checklist and a short Python script for analyzing stakeholder networks.

<div class="callout callout-note">
<p class="callout-title">Quick summary</p>

- Fire, cattle and machetes are human barriers. To remove them, you need to know who causes them and who controls them.
- Separate people who **hold rights** (rights-holders) from people who **have interests** (stakeholders). An interest–influence matrix can easily hide groups that hold rights but have little power.
- Map **actual access**, not just legal boundaries.
- Participatory maps add information that satellite images and government inventories lack, but who holds the pen is itself a question of power.
- FPIC is a multi-step process that includes the right to say no and to withdraw consent. It is not a signature.

</div>

## 1. What a social landscape assessment is and why ANR needs one

ANR speeds up natural succession by removing whatever is blocking it. Shono et al. (2007) list those barriers: degraded soil, competing weeds, and recurring disturbances such as fire, grazing and logging. The first two are ecological. The last three are things people do every year, in specific places, for specific reasons. However carefully you measure your plots, they only show fire scars. They do not tell you who set the fire, why, or who could sit down and negotiate to stop it.

The ANR training materials say this directly. In multi-use landscapes with many actors, grazing, fuelwood cutting and fire are managed mainly through **negotiated by-laws** and **social fencing**. Both work only when they build on existing social cohesion and fair participation (Wilson et al., 2026). At a wider scale, Chazdon and Guariguata (2016) count economic, social and legal factors among the challenges facing large-scale natural regeneration, and Chazdon et al. (2020) show that regeneration outcomes on former agricultural land depend on policy, with some policies backfiring. National-level institutional barriers are covered in [the article on socio-economic barriers](/en/blog/socio-economic-and-policy-barriers-and-enabling-factors-for-assisted-natural-reg/); this one works at the site and landscape scale.

So the social landscape assessment is half of the baseline. The other half is the [biophysical assessment](/en/blog/conducting-biophysical-assessments-at-site-and-landscape-scale/). The training materials illustrate this by overlaying social layers on ecological layers to find places with both high regeneration potential and social feasibility (Wilson et al., 2026). Figure 1 shows the 5-step workflow used in this article.

```mermaid
flowchart TB
    A["1. Stakeholders: identify, categorize, map relationships"] --> B["2. Tenure and resource-use maps"]
    B --> C["3. Participatory mapping, PPGIS"]
    C --> D["4. FPIC: free, prior and informed consent"]
    D --> E["5. Field ethics throughout"]
    E --> F["ANR design, governance and monitoring"]
    D -.->|"community refuses or changes the terms"| A
```

*Figure 1. Five-step social landscape assessment for ANR. Step 5 applies from start to finish; the dashed arrow means FPIC can send you back to the beginning.*

## 2. Conceptual framework: terms to keep apart

### Stakeholders and rights-holders

A stakeholder is anyone with an interest or influence, or who is affected. A rights-holder has statutory or customary rights to land, trees and resources. The first of the ten people-centered rules for ecosystem restoration proposed by Elias et al. (2022) is to recognize the diversity of these groups and the relationships between them; the fourth is to strengthen tenure for marginalized groups. That makes a rights-holder different from one more interested party sitting at the table with businesses or NGOs. Their decisions carry legal or moral weight that other parties' decisions do not.

**Table 1.** Three roles around a hypothetical ANR site in Vietnam's midland hills

| Role | Example | What the assessment must record |
| --- | --- | --- |
| Rights-holder | households under forest protection contracts, communities with customary forest | which rights, papers or custom, who in the household holds them |
| Stakeholder | forest rangers, commune People's Committee, traders, NGOs | interests, influence, relationships with each other |
| Affected people | herders, women collecting bamboo shoots and fuelwood | what they lose if the area is closed off, whether alternatives exist |

### Property and access

Ribot and Peluso (2003) define **access** as the *ability* to benefit from something, as distinct from **property**, the *right* to benefit. Access is more like a "bundle of powers" than a "bundle of rights." Sikor and Lund (2009) add that both rights and access are tied to the exercise of power and authority. In the field you run into this all the time. On paper, a hillside belongs to the forest management board. The people who actually benefit are the herders, because they have the cattle and the trail in.

### Tenure and tenure security

The training materials describe **tenure** as the bundle of rights over land and trees: access, harvest, management and exclusion (Wilson et al., 2026). **Tenure security** is how well those rights are guaranteed. A meta-analysis by Robinson et al. (2014) of 36 studies and 118 cases found that more secure tenure goes with less deforestation, whatever the form of tenure. The policy side of tenure is covered in the article on socio-economic barriers.

### Social fencing, enclosure and exclosure

**Social fencing** means protecting a regeneration area through community agreements instead of physical fences. The training materials suggest key informant interviews to find out whether such arrangements already exist and whether they are feasible (Wilson et al., 2026). Yirdaw and Monge (2018) propose using **enclosure** rather than exclosure in restoration, because enclosure does not shut out all outside influence and can accommodate local livelihood needs.

### The landscape approach

Sayer et al. (2013) set out 10 principles for a landscape approach, emphasizing adaptive management, multi-stakeholder participation and multiple objectives. They identify institutions and governance as a major obstacle. Mansourian (2017) proposes a governance framework to support decision-making in forest landscape restoration (FLR). The results of a social assessment are input data for frameworks like these.

## 3. Step 1: Identify, categorize and analyze relationships among stakeholders

Reed et al. (2009) group stakeholder analysis methods in natural resource management into three categories: **identifying** stakeholders, **differentiating and categorizing** them, and **investigating relationships** between them. A flat list only covers the first.

**Table 2.** Three groups of methods and their outputs

| Group | Question | Common tools | Output | Risk |
| --- | --- | --- | --- | --- |
| Identify | Who is involved? | workshops, KIIs, snowball referrals | list with reasons | missing people who are absent |
| Categorize | How do they differ? | interest–influence matrix, grouping by rights | matrix, Table 1 | hiding marginalized groups |
| Relationships | Who is linked to whom? | Net-Map, social network analysis | network diagram, centrality scores | sensitive relationship data |

Grimble and Wellard (1997) reviewed stakeholder methodologies in natural resource management. Reed (2008) points out that participation does not automatically produce good outcomes. The quality of decisions depends heavily on the process. Participation should therefore be treated as a process, not a toolkit: start as early as possible, select stakeholder representatives systematically, set clear objectives, and use skilled facilitators.

### The interest–influence matrix

The most common categorization tool is the interest–influence matrix, which sorts stakeholders into four quadrants: key players (high interest and high influence), context setters (high influence, low interest), subjects (high interest, low influence) and the crowd. Figure 2 is an example with simulated data.

![Interest–influence matrix for a hypothetical ANR site (1–5 scores, simulated data)](/vault-assets/bv-lesson-6-conducting-assessments-of-the-s-1-en-d98943e4.webp)

*Figure 2. Interest–influence matrix for a hypothetical ANR site (1–5 scores, simulated data). Green dots: holders of statutory or customary rights. Herders and the supporting NGO share the point (4, 2), so they share one dot.*

Look at the lower right corner. Women collecting bamboo shoots and fuelwood have high interest (5/5) but the lowest influence, even though they hold customary harvesting rights. If you follow the usual formula of managing key players closely and merely informing subjects, the project will push out exactly the people who stand to lose the most. That is why rules 1 and 4 of Elias et al. (2022) call for separating out rights-holders before assigning quadrants. The training materials also require including groups that are easily overlooked: women, youth, migrants and tenants (Wilson et al., 2026).

### Network analysis

Prell et al. (2009) show that social network analysis complements stakeholder analysis by revealing who sits at the center and who sits at the edge of a network, which helps avoid reinforcing marginalization. The training materials suggest multi-stakeholder workshops to map collaboration, find **bridging organizations** (for example, brokers between farmers and herders) and gauge levels of trust (Wilson et al., 2026). The World Resources Institute (WRI) guide uses Net-Map and questionnaires to map the relationships, priorities and values of restoration actors (Buckingham et al., 2018).

The code below assigns matrix quadrants, computes degree and betweenness centrality for a hypothetical network, and prints the rights-holders with low influence.

```python
import pandas as pd
import networkx as nx

# Simulated data: 1–5 scores assigned by the assessment team after workshops and KIIs
actors = pd.DataFrame({
    "actor": ["Commune People's Committee", "Forest ranger station", "Protection forest board",
              "Village head", "Contracted households", "Herders",
              "Women collecting shoots, fuelwood", "Adjacent acacia growers",
              "Commune Women's Union", "Supporting NGO", "Acacia traders", "Migrant youth"],
    "interest":  [3, 4, 5, 4, 5, 4, 5, 4, 3, 4, 2, 2],
    "influence": [5, 5, 4, 4, 3, 2, 1, 3, 3, 2, 3, 1],
    "has_rights": [0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1],  # statutory or customary rights
})

def quadrant(r, cutoff=3):
    if r.interest > cutoff and r.influence > cutoff:
        return "key player"
    if r.interest > cutoff:
        return "subject"
    if r.influence > cutoff:
        return "context setter"
    return "crowd"

actors["quadrant"] = actors.apply(quadrant, axis=1)

# Collaboration ties recorded in the Net-Map exercise (undirected)
ties = [
    ("Forest ranger station", "Commune People's Committee"),
    ("Forest ranger station", "Protection forest board"),
    ("Protection forest board", "Contracted households"),
    ("Commune People's Committee", "Village head"),
    ("Village head", "Contracted households"), ("Village head", "Herders"),
    ("Village head", "Commune Women's Union"),
    ("Commune Women's Union", "Women collecting shoots, fuelwood"),
    ("Herders", "Adjacent acacia growers"),
    ("Adjacent acacia growers", "Acacia traders"),
    ("Supporting NGO", "Commune Women's Union"),
    ("Supporting NGO", "Protection forest board"),
    ("Commune People's Committee", "Commune Women's Union"),
]
G = nx.Graph()
G.add_nodes_from(actors["actor"])
G.add_edges_from(ties)

actors["degree"] = actors["actor"].map(dict(G.degree()))
actors["betweenness"] = actors["actor"].map(nx.betweenness_centrality(G)).round(2)
print(f"Network density: {nx.density(G):.2f}")
print(actors.sort_values("betweenness", ascending=False).to_string(index=False))

# Flag: rights-holders who land in the "subject" or "crowd" quadrant
overlooked = actors[(actors.has_rights == 1) & actors.quadrant.isin(["subject", "crowd"])]
print("\nRights-holders with low influence:", ", ".join(overlooked["actor"]))
print("No ties:", ", ".join(n for n in G if G.degree(n) == 0))
```

The result: the village head has the highest betweenness (0.44) and is the only link between the herders and the commune authorities and rangers. The Commune Women's Union sits in the crowd quadrant of the matrix but has 4 ties and a betweenness of 0.25; it is the only channel to the women who collect bamboo shoots. Migrant youth, who in this example will inherit their families' land, have no ties at all. The matrix tells you who is strong and who is weak. The network tells you whom information passes through. They answer different questions, so you need both.

![Hypothetical collaboration network](/vault-assets/bv-lesson-6-conducting-assessments-of-the-s-2-en-631eebed.webp)

*Figure 3. Hypothetical collaboration network; node size is proportional to betweenness, green dots are rights-holders.*

A real example from the training materials is the ANR network in the Philippines. Local governments passed resolutions recognizing "ANR zones." The Department of Environment and Natural Resources (DENR) provided the legal framework and technical bulletins that shifted the emphasis from tree planting to ANR. Farmers and civic groups patrolled and built firebreaks. Civil society organizations ran training, and researchers confirmed cost-effectiveness (Wilson et al., 2026).

## 4. Step 2: Tenure and resource-use maps

This step puts the question of who uses what, where and under which rules onto a map. The minimum layers are: legal boundaries (allocated land, special-use forest, management zones); customary rights; grazing areas and livestock trails; fuelwood and non-timber forest product collection areas; fire hotspots and ignition sources (swidden burning, grass burning); and disputed areas.

Ribot and Peluso (2003) propose analyzing access by tracing the means, relations and processes that let each actor benefit. Applied to a map, each use zone needs extra notes: who actually benefits and how (capital, labor, connections to officials, road access), whether or not they hold formal rights.

In practice, work from the paperwork out to the field. Start with the boundary maps and land and forest allocation records kept by the commune and the ranger station. Print the area on a large-format satellite image. Then walk transects with herders, fuelwood collectors and the acacia growers on the boundary, marking directly on the printout. Open questions such as "Where do your cattle feed in the dry season?" usually get more accurate answers than questions about rights. Wherever the paper map and the walked map disagree, access differs from property. Those are also the places where conflict tends to start once an area is closed off for regeneration.

The training materials propose three tenure indicators: the share of households with recognized rights in the ANR area, broken down by the gender of the plot holder; how clear the rules on tree ownership, harvesting and benefit sharing are; and perceived tenure security, broken down for men, women and youth (Wilson et al., 2026).

Each human disturbance on the list from Shono et al. (2007) needs its own map layer before you can work out a response (Table 3).

**Table 3.** From barrier to intervention

| Barrier | Behavior, people involved | Map layer | Suggested intervention |
| --- | --- | --- | --- |
| Fire | swidden burning, burning grass for cattle feed | ignition sources, burning season | firebreaks, fire by-laws |
| Grazing | herders, households with livestock | pastures, trails | grazing agreements, enclosure |
| Timber and fuelwood cutting | households short of fuel, timber sellers | fuelwood areas | alternative fuelwood areas, social fencing |

Interventions taken from the training materials (Wilson et al., 2026) and Yirdaw and Monge (2018).

The Niger example in the training materials shows how much tree tenure matters. When the state owned every tree, farmers had no incentive to let trees grow. The materials state that a 2020 law gave clear rights to landowners (not checked against the legal text), and that inter-village committees are recognized by both the government and traditional leaders (Wilson et al., 2026). Sendzimir et al. (2011) report more than 5 million ha regreened in the Maradi and Zinder regions. Farmer-managed natural regeneration (FMNR) is covered in [the article on integrating ANR with production](/en/blog/integrating-anr-with-crop-timber-or-livestock-production/).

A Vietnamese example: the zoning report for the Quảng Nam Saola Nature Reserve records forest fires and encroachment in the ecological restoration subzone, in areas next to villagers' plantations that are easy to reach. The same report recommends assisted natural regeneration for that very subzone (WWF-Việt Nam, n.d.). In other words, the area proposed for ANR is the place where land uses overlap most clearly. In places like that, you need tenure and resource-use maps before any talk of closing the area off.

Figure 4 summarizes the overlay idea from the training materials.

```mermaid
flowchart TB
    S["Ecological layers: degradation, land use, vegetation, rainfall and soil"] --> X["ANR opportunity and risk analysis"]
    H["Social layers: tenure, rules, participation, networks"] --> X
    X --> P1["High feasibility: start here"]
    X --> P2["High potential, high conflict: prioritize facilitation"]
    X --> P3["High conflict risk: do not close off yet"]
```

*Figure 4. Overlaying social layers on ecological layers to sort areas into three groups, redrawn from the ANR training materials (Wilson et al., 2026).*

## 5. Step 3: Participatory mapping and PPGIS

Participatory mapping puts local people's spatial knowledge on a map. Common forms include sketch maps on the ground or on paper, drawing on printed satellite images, participatory 3D modelling (P3DM) and digital PPGIS (public participation GIS). The training materials list social and resource mapping as part of the PRA toolkit (Wilson et al., 2026).

**Table 4.** Choosing a form of participatory mapping

| Form | Cost | Skills | Spatial accuracy | Notes |
| --- | --- | --- | --- | --- |
| Sketch map | low | facilitation | low | fast, suits the diagnostic stage |
| Drawing on printed satellite images | low to medium | image reading, GIS | medium | can be digitized |
| P3DM | high | facilitation, handcraft | medium | suits steep landscapes and group debate |
| Digital PPGIS | medium to high | GIS, devices | high | hard for people who rarely use phones |

Table compiled for this article; cost levels are relative.

Evidence for what participatory mapping adds comes from many places. In Indonesia, 21 maps drawn with communities in 7 villages, covering 270,000 ha, added 39 land-cover classes to the 8 classes of the original remote-sensing assessment, along with information on drivers of change, territorial disputes and land status (Beaudoin et al., 2016). In Ghana, communities located threats inside the forest and identified who caused them, information missing from government agency inventories (Somuah et al., 2021). In a restoration landscape in Western Rwanda, a PPGIS survey recorded 3,047 value points: landless people prioritized crop production, wealthier landowners emphasized water sources, and residents worried that exotic species used in restoration could reduce their access to resources (Ndayizeye et al., 2026). In the Eastern Amazon of Brazil, semi-structured interviews (n = 79), traditional ecological knowledge and reference forest plots were combined to design riparian forest restoration with relocated communities (Celentano et al., 2014). Damastuti and de Groot (2019) used participatory ecosystem service mapping for community-based mangrove rehabilitation in Demak, Indonesia. Fagerholm et al. (2013) combined expert and local knowledge to characterize the landscape for community forest management in Zanzibar. In Suriname, Best et al. (2021) used P3DM, games and scenario building for inclusive landscape governance and found that facilitation skills strongly shaped the results.

But maps are also instruments of power. Chambers (2006) shows that the mapping medium and the style of facilitation affect who takes part and what comes out, and he suggests always asking: whose map is it, who is empowered and who is disempowered, who gains and who loses? Somuah et al. (2021) note that spatial knowledge must be produced and used inclusively.

The Quảng Nam Saola report is a good place to raise design questions. Its threat layer was built from discussions with the reserve management board and expert field surveys. The report proposes a workshop with the six buffer-zone communes to announce the boundaries after the provincial People's Committee approves them (WWF-Việt Nam, n.d.). If the threat map had been drawn with residents before zoning, as in Ghana or Indonesia, planners might have learned more about who burns, why and where.

## 6. Toolbox: five methods and a set of social baseline indicators

The training materials list five methods, to be combined and adapted to context (Wilson et al., 2026):

- **PRA** (participatory rural appraisal): social and resource maps, transect walks, seasonal calendars, priority ranking, and separate sessions by gender, age and livelihood. Shows who uses land, trees and pastures, and how ANR will change their access and workload.
- **FGD** (focus group discussion): separate groups for women, men, youth and Indigenous communities; explores gender and generational roles and norms around tree use.
- **Household survey**: structured questionnaires with data disaggregated by gender and age; produces quantitative indicators on tenure, division of labor and benefit sharing that feed straight into the monitoring framework.
- **KII** (key informant interview): traditional leaders, committees, local officials; records by-laws and how they are enforced, dispute resolution mechanisms and social fencing.
- **Social network mapping**: see section 3.

No method is enough on its own. Household survey numbers need focus groups to explain them. What key informants say needs other sources to cross-check it.

**Table 5.** Social baseline indicators (short list)

| Component | Example indicator | Main method |
| --- | --- | --- |
| Tenure and rights | % of households with recognized rights, by gender | household survey |
| Institutions and rules | whether grazing, fire and tree committees meet and enforce rules; frequency of conflicts | KII, FGD |
| Participation | % of women, youth and Indigenous people in meetings and leadership positions | attendance lists, KII |
| Roles, knowledge | division of patrolling and pruning by gender and age; species knowledge | FGD, species ranking |
| Benefits | preferred products by group; perceived fairness | FGD, household survey |
| Networks | tie density; presence of bridging actors; trust levels | SNA, FGD |

Adapted from the indicator tables in Wilson et al. (2026).

Social baseline indicators are the starting point for measuring change when [monitoring ANR](/en/blog/monitoring-anr-part-1-establishing-baseline-control-and-reference-sites-and-data/).

## 7. Step 4: FPIC, consent as a process

The FAO (2016) manual treats free, prior and informed consent (FPIC) as a right of Indigenous peoples, recognized by the United Nations Declaration on the Rights of Indigenous Peoples (UNDRIP), and as good practice with local communities. What each word means:

- **Free**: voluntary, without coercion or manipulation.
- **Prior**: before decisions are made and before activities begin.
- **Informed**: with sufficient, objective information in a suitable language and format.
- **Consent**: a collective decision by rights-holders, made through the community's own decision-making process, including the right to refuse and to withdraw consent.

**Table 6.** Six FPIC steps according to FAO (2016), paraphrased

| Step | Main tasks | Links to which step in this article |
| --- | --- | --- |
| 1 | Identify the communities concerned and their representatives | Step 1 |
| 2 | Document geographic and demographic information through participatory mapping | Steps 2–3 |
| 3 | Participatory communication plan, repeated discussions | Toolbox |
| 4 | Reach consent, record needs, agree on feedback and grievance mechanisms | — |
| 5 | Participatory monitoring and evaluation of the agreement | Section 9 |
| 6 | Document lessons learned | Section 9 |

In Vietnam, Pham et al. (2015) analyzed three FPIC experiments under REDD+ and found that FPIC is more readily accepted when it builds on the national legal framework for citizens' rights, and that it should be designed as a learning process tailored to local needs. For sites like the Quảng Nam Saola reserve, whose buffer zone is home to six ethnic minority groups with the Cơ Tu as the largest (WWF-Việt Nam, n.d.), the word "prior" has a concrete meaning: consult before zoning, not announce after approval.

<div class="callout callout-warning">
<p class="callout-title">Common misreadings of FPIC</p>

- Treating a signed village meeting as consent. According to FAO (2016), consent results from repeated discussion and must follow the community's own way of making decisions.
- Working only with the village head. In the example in Figure 3, the village head is the best connector but does not represent the women who collect bamboo shoots or the migrant youth.
- Sharing information only in the national language and in writing, when "informed" requires a language and format that suit the audience.
- Not saying up front what happens if the community refuses. The right to say "no" is real only if that option is accepted from the start.

</div>

## 8. Step 5: Ethics when interviewing communities

Brittain et al. (2020) describe three groups of challenges in conservation research involving people: ethical review procedures, value conflicts and power relations. Their main recommendation is **reflexivity**, meaning awareness of how researchers themselves affect the research.

The FAO (2016) manual gives concrete practices: tell communities they have the right to say "no" (p. 24); on sensitive issues, ask the community what may be recorded (p. 25); let respondents remain anonymous and share results back (p. 29). The same principle should apply to sensitive location data such as hunting spots or illegal logging sites. A map like that could be used to penalize the very people who pointed out the places. This is the article's own inference, not an FAO example.

**Table 7.** Field ethics checklist

| When | What to do |
| --- | --- |
| Before | get permission from local authorities and community leaders; translate consent forms into the local language; decide which data not to collect |
| During | explain the right to refuse; ask what may be recorded, photographed or geolocated; split groups when powerful people are present |
| After | anonymize and coarsen sensitive coordinates; return results to the community; store data securely |

## 9. From assessment to ANR planning and monitoring

The Restoration Opportunities Assessment Methodology (ROAM) from IUCN and WRI is a flexible, low-cost framework for identifying FLR opportunities at the national or subnational level (Laestadius et al., 2014). WRI's Mapping Social Landscapes guide adds the social side, especially landscape governance, which the road-test edition of ROAM lacked, and it has been tested in Brazil, India, Indonesia, Kenya, Mexico and Rwanda (Buckingham et al., 2018).

The training materials lay out an 8-step process for making ANR community-owned, equitable and durable; the first three steps belong to the social assessment (Figure 5).

```mermaid
flowchart TB
    subgraph SA["Social assessment"]
        A1["1. Scoping: user groups, overlooked groups"] --> A2["2. Participatory diagnosis"]
        A2 --> A3["3. Awareness raising, demonstrations"]
    end
    subgraph CE["Meaningful community engagement"]
        B4["4. Joint planning, site selection"] --> B5["5. Co-develop fire, grazing and harvest by-laws"]
        B5 --> B6["6. Incentives, livelihood integration"]
        B6 --> B7["7. Capacity building"]
        B7 --> B8["8. Strengthen social capital, monitor with residents"]
    end
    A3 --> B4
```

*Figure 5. The 8-step community engagement process in ANR, redrawn from Wilson et al. (2026).*

Stakeholder analysis results feed into coordination mechanisms under a landscape approach (Sayer et al., 2013; Mansourian, 2017). In the hypothetical example from section 3, the assessment turns into decisions fairly directly. Ask the village head to convene the workshop with herders, since the village head is the only bridge. Hold a separate session for the women who collect bamboo shoots, organized through the Commune Women's Union. Find a way to reach the migrant youth before finalizing the by-laws, since they hold rights to family land but are absent from the network. Put grazing agreements and alternative fuelwood areas at the top of the task list for step 5. At step 8, participatory monitoring is worth considering: Evans et al. (2018) conclude from their synthesis that local people can collect accurate data on forest change, its drivers and threats, at about one-third of the cost of experts. A review by Brown and Gabrys (2026) of community-led landscape regeneration organizes engagement factors under four themes: community organization, land ownership, connection and land values.

## 10. Limitations and evidence gaps

Evidence on participatory mapping comes mostly from case studies (Indonesia, Ghana, Rwanda, Brazil, Suriname, Zanzibar), which are hard to generalize. Among the sources consulted for this article, no peer-reviewed study directly measured the effect of social assessments or participatory mapping on ANR success rates.

Even for participation in general, Reed (2008) observes that few claims about its benefits have been tested, though there is evidence that participation improves decisions through more complete information. Tokenistic participation and elite capture are constant risks (Chambers, 2006; Reed, 2008). Facilitation takes time and skill (Best et al., 2021). Sensitive data can harm participants if ethical standards are lacking (Brittain et al., 2020).

The Niger and Philippines examples come from the training materials, not peer-reviewed research. The figure of more than 5 million ha matches Sendzimir et al. (2011); the 2020 law on tree rights in Niger appears only in the training materials and has not been checked against the legal text. The matrix and network example in section 3 uses simulated data to illustrate how to read the results. In the field, the 1–5 scores are subjective estimates by the assessment team, so record who assigned them and what information they were based on.

## 11. Five questions to answer before closing off a site

Once the tree survey is done, you have half a baseline. Before you close off a site for regeneration, make sure you can answer these five questions:

1. Who holds rights to the land and trees, under statutory or customary law?
2. Who uses what, where, and what makes that use possible?
3. Who causes fire, grazing and fuelwood cutting, and who can control them?
4. Has the community agreed, and can it refuse?
5. Who will monitor, and with which indicators?

Implementation examples are in [the article on ANR case studies without enrichment planting](/en/blog/case-studies-of-anr-part-1-without-enrichment-planting/); how to present results to communities and funders is in [the article on communicating ANR benefits](/en/blog/communicating-the-benefits-of-anr/).

## References

Beaudoin, G., Rafanoharana, S., Boissière, M., Wijaya, A., & Wardhana, W. (2016). Completing the picture: Importance of considering participatory mapping for REDD+ measurement, reporting and verification (MRV). *PLOS ONE, 11*(12), e0166592. https://doi.org/10.1371/journal.pone.0166592

Best, L., Fung-Loy, K., Ilahibaks, N., Ramirez-Gomez, S. O. I., & Speelman, E. N. (2021). Toward inclusive landscape governance in contested landscapes: Exploring the contribution of participatory tools in the Upper Suriname River Basin. *Environmental Management, 68*(5), 683–700. https://doi.org/10.1007/s00267-021-01504-8

Brittain, S., Ibbett, H., de Lange, E., Dorward, L., Hoyte, S., Marino, A., Milner-Gulland, E. J., Newth, J., Rakotonarivo, S., Veríssimo, D., & Lewis, J. (2020). Ethical considerations when conservation research involves people. *Conservation Biology, 34*(4), 925–933. https://doi.org/10.1111/cobi.13464

Brown, D., & Gabrys, J. (2026). Community-led landscape regeneration: A review of and framework for engagement in restoration initiatives. *Ambio, 55*(2), 227–244. https://doi.org/10.1007/s13280-025-02236-3

Buckingham, K., Ray, S., Morales, A. G., Singh, R., Martin, D., Wicaksono, S., Chrysolite, H., Minnick, A., Johnston, L., & Arakwiye, B. (2018). *Mapping social landscapes: A guide to identifying the networks, priorities, and values of restoration actors*. World Resources Institute. https://www.wri.org/research/mapping-social-landscapes-guide-identifying-networks-priorities-and-values-restoration

Celentano, D., Rousseau, G. X., Engel, V. L., Façanha, C. L., de Oliveira, E. M., & de Moura, E. G. (2014). Perceptions of environmental change and use of traditional knowledge to plan riparian forest restoration with relocated communities in Alcântara, Eastern Amazon. *Journal of Ethnobiology and Ethnomedicine, 10*, 11. https://doi.org/10.1186/1746-4269-10-11

Chambers, R. (2006). Participatory mapping and geographic information systems: Whose map? Who is empowered and who disempowered? Who gains and who loses? *The Electronic Journal of Information Systems in Developing Countries, 25*(1), 1–11. https://doi.org/10.1002/j.1681-4835.2006.tb00163.x

Chazdon, R. L., & Guariguata, M. R. (2016). Natural regeneration as a tool for large-scale forest restoration in the tropics: Prospects and challenges. *Biotropica, 48*(6), 716–730. https://doi.org/10.1111/btp.12381

Chazdon, R. L., Lindenmayer, D., Guariguata, M. R., Crouzeilles, R., Rey Benayas, J. M., & Lazos Chavero, E. (2020). Fostering natural forest regeneration on former agricultural land through economic and policy interventions. *Environmental Research Letters, 15*(4), 043002. https://doi.org/10.1088/1748-9326/ab79e6

Damastuti, E., & de Groot, R. (2019). Participatory ecosystem service mapping to enhance community-based mangrove rehabilitation and management in Demak, Indonesia. *Regional Environmental Change, 19*(1), 65–78. https://doi.org/10.1007/s10113-018-1378-7

Elias, M., Kandel, M., Mansourian, S., Meinzen-Dick, R., Crossland, M., Joshi, D., Kariuki, J., Lee, L. C., McElwee, P., Sen, A., Sigman, E., Singh, R., Adamczyk, E. M., Addoah, T., Agaba, G., Alare, R. S., Anderson, W., Arulingam, I., Bellis, S. K. V., … Winowiecki, L. (2022). Ten people-centered rules for socially sustainable ecosystem restoration. *Restoration Ecology, 30*(4), e13574. https://doi.org/10.1111/rec.13574

Evans, K., Guariguata, M. R., & Brancalion, P. H. S. (2018). Participatory monitoring to connect local and global priorities for forest restoration. *Conservation Biology, 32*(3), 525–534. https://doi.org/10.1111/cobi.13110

Fagerholm, N., Käyhkö, N., & Van Eetvelde, V. (2013). Landscape characterization integrating expert and local spatial knowledge of land and forest resources. *Environmental Management, 52*(3), 660–682. https://doi.org/10.1007/s00267-013-0121-x

FAO. (2016). *Free prior and informed consent: An indigenous peoples' right and a good practice for local communities – Manual for project practitioners*. Food and Agriculture Organization of the United Nations. https://www.fao.org/3/I6190E/i6190e.pdf

Grimble, R., & Wellard, K. (1997). Stakeholder methodologies in natural resource management: A review of principles, contexts, experiences and opportunities. *Agricultural Systems, 55*(2), 173–193. https://doi.org/10.1016/S0308-521X(97)00006-1

Laestadius, L., Maginnis, S., Rietbergen-McCracken, J., Saint-Laurent, C., Shaw, D., & Verdone, M. (2014). *A guide to the Restoration Opportunities Assessment Methodology (ROAM): Assessing forest landscape restoration opportunities at the national or sub-national level* (Working paper, road-test edition). IUCN & WRI. https://portals.iucn.org/library/node/44852

Mansourian, S. (2017). Governance and forest landscape restoration: A framework to support decision-making. *Journal for Nature Conservation, 37*, 21–30. https://doi.org/10.1016/j.jnc.2017.02.010

Ndayizeye, G., Kmoch, L., Baumann, M., Nsengimana, V., Fischer, J., & Plieninger, T. (2026). Participatory mapping of local people's values in restoration landscapes in Western Rwanda. *Restoration Ecology, 34*(1), e70217. https://doi.org/10.1111/rec.70217

Pham, T., Castella, J.-C., Lestrelin, G., Mertz, O., Le, D., Moeliono, M., Nguyen, T., Vu, H., & Nguyen, T. (2015). Adapting free, prior, and informed consent (FPIC) to local contexts in REDD+: Lessons from three experiments in Vietnam. *Forests, 6*(7), 2405–2423. https://doi.org/10.3390/f6072405

Prell, C., Hubacek, K., & Reed, M. (2009). Stakeholder analysis and social network analysis in natural resource management. *Society & Natural Resources, 22*(6), 501–518. https://doi.org/10.1080/08941920802199202

Reed, M. S. (2008). Stakeholder participation for environmental management: A literature review. *Biological Conservation, 141*(10), 2417–2431. https://doi.org/10.1016/j.biocon.2008.07.014

Reed, M. S., Graves, A., Dandy, N., Posthumus, H., Hubacek, K., Morris, J., Prell, C., Quinn, C. H., & Stringer, L. C. (2009). Who's in and why? A typology of stakeholder analysis methods for natural resource management. *Journal of Environmental Management, 90*(5), 1933–1949. https://doi.org/10.1016/j.jenvman.2009.01.001

Ribot, J. C., & Peluso, N. L. (2003). A theory of access. *Rural Sociology, 68*(2), 153–181. https://doi.org/10.1111/j.1549-0831.2003.tb00133.x

Robinson, B. E., Holland, M. B., & Naughton-Treves, L. (2014). Does secure land tenure save forests? A meta-analysis of the relationship between land tenure and tropical deforestation. *Global Environmental Change, 29*, 281–293. https://doi.org/10.1016/j.gloenvcha.2013.05.012

Sayer, J., Sunderland, T., Ghazoul, J., Pfund, J.-L., Sheil, D., Meijaard, E., Venter, M., Boedhihartono, A. K., Day, M., Garcia, C., van Oosten, C., & Buck, L. E. (2013). Ten principles for a landscape approach to reconciling agriculture, conservation, and other competing land uses. *Proceedings of the National Academy of Sciences, 110*(21), 8349–8356. https://doi.org/10.1073/pnas.1210595110

Sendzimir, J., Reij, C. P., & Magnuszewski, P. (2011). Rebuilding resilience in the Sahel: Regreening in the Maradi and Zinder regions of Niger. *Ecology and Society, 16*(3), 1. https://doi.org/10.5751/ES-04198-160301

Shono, K., Cadaweng, E. A., & Durst, P. B. (2007). Application of assisted natural regeneration to restore degraded tropical forestlands. *Restoration Ecology, 15*(4), 620–626. https://doi.org/10.1111/j.1526-100X.2007.00274.x

Sikor, T., & Lund, C. (2009). Access and property: A question of power and authority. *Development and Change, 40*(1), 1–22. https://doi.org/10.1111/j.1467-7660.2009.01503.x

Somuah, D. P., Ros-Tonen, M. A. F., & Baud, I. (2021). Local spatialized knowledge of threats to forest conservation in Ghana's High Forest Zone. *Environmental Management, 68*(5), 738–754. https://doi.org/10.1007/s00267-021-01455-0

Wilson, S., Karambiri, M., Soriaga, R., & Chazdon, R. (2026). *Lesson 6: Conducting assessments of the social landscape* [Lecture slides]. ANR Practitioner Training Program 2026, Learning for Nature. https://www.learningfornature.org/wp-content/uploads/2020/09/ERIP-ANR-Lesson-6-English-.pdf (accessed December 26, 2026; 2026 edition, the URL keeps a 2020 upload folder)

WWF-Việt Nam. (n.d.). *Báo cáo phân vùng điều tra đa dạng sinh học Khu bảo tồn Saola Quảng Nam, tỉnh Quảng Nam* [Biodiversity survey zoning report for the Quảng Nam Saola Nature Reserve, Quảng Nam Province] [Project report; 2018 data; not published online]. USAID Green Annamites project.

Yirdaw, E., & Monge, A. (2018). Reconsidering what enclosure and exclosure mean in restoration ecology. *Restoration Ecology, 26*(1), 45–47. https://doi.org/10.1111/rec.12569
