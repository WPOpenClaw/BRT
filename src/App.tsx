import { useState, useEffect, useCallback, lazy, Suspense } from 'react';
import { Tabs, TabsList, TabsTrigger, TabsContent } from './components/ui/tabs';
import {
  Home,
  Telescope,
  Orbit,
  Network,
  Atom,
  Dna,
  FlaskConical,
  Box,
  Bug,
  Waves,
  BarChart3,
  CircleDot,
  FunctionSquare,
  FileText,
  Layers,
  Star,
  Flame,
  Scale,
  Link,
  BookOpen,
  Target,
  Library,
  GitCompare,
  Globe,
  Hexagon,
  Radio,
  ShieldCheck,
  Zap,
} from 'lucide-react';
import { ParameterProvider } from './contexts/ParameterContext';
import { ErrorBoundary } from './components/ErrorBoundary';

const HomeTab = lazy(() => import('./components/tabs/HomeTab'));
const CosmologyTab = lazy(() => import('./components/tabs/CosmologyTab'));
const GalaxiesTab = lazy(() => import('./components/tabs/GalaxiesTab'));
const ClustersTab = lazy(() => import('./components/tabs/ClustersTab'));
const CompactObjectsTab = lazy(() => import('./components/tabs/CompactObjectsTab'));
const QuantumNistTab = lazy(() => import('./components/tabs/QuantumNistTab'));
const BiologyTab = lazy(() => import('./components/tabs/BiologyTab'));
const CollapseTab = lazy(() => import('./components/tabs/CollapseTab'));
const BlackHoleVisualizerTab = lazy(() => import('./components/tabs/BlackHoleVisualizerTab'));
const BioEmergenceSandboxTab = lazy(() => import('./components/tabs/BioEmergenceSandboxTab'));
const QuantumSimulatorTab = lazy(() => import('./components/tabs/QuantumSimulatorTab'));
const CambrianSimulationTab = lazy(() => import('./components/tabs/CambrianSimulationTab'));
const DerivationsTab = lazy(() => import('./components/tabs/DerivationsTab'));
const StatsExportsTab = lazy(() => import('./components/tabs/StatsExportsTab'));
const PaperTab = lazy(() => import('./components/tabs/PaperTab'));
const JWSTTab = lazy(() => import('./components/tabs/JWSTTab'));
const QGPTab = lazy(() => import('./components/tabs/QGPTab'));
const BaryogenesisTab = lazy(() => import('./components/tabs/BaryogenesisTab'));
const ReplicatorChainTab = lazy(() => import('./components/tabs/ReplicatorChainTab'));
const ReferencesTab = lazy(() => import('./components/tabs/ReferencesTab'));
const ConstraintsTab = lazy(() => import('./components/tabs/ConstraintsTab'));
const TruthLibraryTab = lazy(() => import('./components/tabs/TruthLibraryTab'));
const CrossDomainTab = lazy(() => import('./components/tabs/CrossDomainTab'));
const IronCrossDomainTab = lazy(() => import('./components/tabs/IronCrossDomainTab'));
const GenesisGeometryTab = lazy(() => import('./components/tabs/GenesisGeometryTab'));
const HexalogyTab = lazy(() => import('./components/tabs/HexalogyTab'));
const SetiTab = lazy(() => import('./components/tabs/SetiTab'));
const FalsificationTab = lazy(() => import('./components/tabs/FalsificationTab'));
const ToeAssessmentTab = lazy(() => import('./components/tabs/ToeAssessmentTab'));
const WarpBubbleTab = lazy(() => import('./components/tabs/WarpBubbleTab'));
const FeNiBridgeTab = lazy(() => import('./components/tabs/FeNiBridgeTab'));
const PropulsionTab = lazy(() => import('./components/tabs/PropulsionTab'));
const ColdSpotTab = lazy(() => import('./components/tabs/ColdSpotTab'));
const BITrainingTab = lazy(() => import('./components/tabs/BITrainingTab'));
const MethodologyTab = lazy(() => import('./components/tabs/MethodologyTab'));
const DimensionTowerTab = lazy(() => import('./components/tabs/DimensionTowerTab'));

// Tab groups with visual separators
const tabGroups = [
  {
    label: 'Overview',
    tabs: [
      { value: 'home', label: 'Home', icon: Home },
    ],
  },
  {
    label: 'Cosmology',
    tabs: [
      { value: 'cosmology', label: 'Cosmology', icon: Telescope },
      { value: 'coldspot', label: 'Cold Spot', icon: CircleDot },
      { value: 'jwst', label: 'JWST', icon: Star },
    ],
  },
  {
    label: 'Gravity',
    tabs: [
      { value: 'galaxies', label: 'Galaxies', icon: Orbit },
      { value: 'clusters', label: 'Clusters', icon: Network },
      { value: 'compact', label: 'Compact Objects', icon: CircleDot },
      { value: 'seti', label: 'SETI & Fermi', icon: Radio },
    ],
  },
  {
    label: 'Quantum & Emergence',
    tabs: [
      { value: 'quantum', label: 'Quantum & NIST', icon: Atom },
      { value: 'biology', label: 'Biology', icon: Dna },
      { value: 'qgp', label: 'QGP', icon: Flame },
      { value: 'baryogenesis', label: 'Baryogenesis', icon: Scale },
      { value: 'replicator', label: 'Replicator Chain', icon: Link },
      { value: 'bitraining', label: 'BI Training', icon: Atom },
      { value: 'dimensiontower', label: 'Dimension Tower', icon: Layers },
    ],
  },
  {
    label: 'Simulations',
    tabs: [
      { value: 'collapse', label: 'Collapse', icon: FlaskConical },
      { value: 'blackhole', label: '3D Black Hole', icon: Box },
      { value: 'biosandbox', label: 'Bio Sandbox', icon: Bug },
      { value: 'quantumsim', label: 'Quantum Sim', icon: Waves },
      { value: 'cambrian', label: 'Cambrian Sim', icon: Layers },
      { value: 'genesis', label: 'Genesis Geometry', icon: Globe },
      { value: 'warpbubble', label: 'Warp Bubble', icon: Zap },
      { value: 'propulsion', label: 'Propulsion', icon: Flame },
    ],
  },
  {
    label: 'Analysis',
    tabs: [
      { value: 'toe', label: 'TOE Assessment', icon: ShieldCheck },
      { value: 'methodology', label: 'Methodology', icon: BookOpen },
      { value: 'falsification', label: 'Falsification', icon: Target },
      { value: 'hexalogy', label: 'Hexalogy', icon: Hexagon },
      { value: 'truthlibrary', label: 'Truth Library', icon: Library },
      { value: 'crossdomain', label: 'Cross-Domain', icon: GitCompare },
      { value: 'iron', label: 'Iron (Fe)', icon: Atom },
      { value: 'feni', label: 'Fe-Ni Bridge', icon: Link },
      { value: 'constraints', label: 'Constraints', icon: Target },
      { value: 'derivations', label: 'Derivations & Math', icon: FunctionSquare },
      { value: 'stats', label: 'Stats & Exports', icon: BarChart3 },
      { value: 'paper', label: 'Paper', icon: FileText },
      { value: 'references', label: 'References', icon: BookOpen },
    ],
  },
];

// All valid tab values for hash routing
const allTabs = new Set(tabGroups.flatMap(g => g.tabs.map(t => t.value)));

// Find which group a tab belongs to
function findGroupIndex(tabValue: string): number {
  return tabGroups.findIndex(g => g.tabs.some(t => t.value === tabValue));
}

// Read initial tab from URL hash
function getInitialTab(): string {
  const hash = window.location.hash.slice(1);
  return allTabs.has(hash) ? hash : 'home';
}

export default function App() {
  const [activeTab, setActiveTab] = useState(getInitialTab);
  const [activeGroup, setActiveGroup] = useState(() => findGroupIndex(getInitialTab()));

  // Sync hash → state on browser back/forward
  useEffect(() => {
    const onHashChange = () => {
      const hash = window.location.hash.slice(1);
      if (allTabs.has(hash) && hash !== activeTab) {
        setActiveTab(hash);
        setActiveGroup(findGroupIndex(hash));
      }
    };
    window.addEventListener('hashchange', onHashChange);
    return () => window.removeEventListener('hashchange', onHashChange);
  }, [activeTab]);

  // When a tab is selected, update the group and URL hash
  const handleTabChange = useCallback((tabValue: string) => {
    setActiveTab(tabValue);
    setActiveGroup(findGroupIndex(tabValue));
    window.history.pushState(null, '', `#${tabValue}`);
  }, []);

  // When a group is clicked, switch to its first tab (or stay if already in group)
  const handleGroupClick = useCallback((groupIndex: number) => {
    setActiveGroup(groupIndex);
    const group = tabGroups[groupIndex];
    const currentInGroup = group.tabs.some(t => t.value === activeTab);
    if (!currentInGroup) {
      const newTab = group.tabs[0].value;
      setActiveTab(newTab);
      window.history.pushState(null, '', `#${newTab}`);
    }
  }, [activeTab]);

  const currentGroup = tabGroups[activeGroup];

  return (
    <ParameterProvider>
      <div className="min-h-screen bg-slate-950 text-slate-50 flex flex-col">
        {/* Header */}
        <header className="bg-slate-900 border-b border-slate-800 px-6 py-4 sticky top-0 z-20">
          <div className="flex items-center gap-4">
            <div className="bg-indigo-600 p-2 rounded-lg">
              <Waves size={22} className="text-white" />
            </div>
            <div>
              <h1 className="text-2xl font-bold tracking-tight">
                WPOpenClaw / BRT: Bounded Resonance Theory
              </h1>
              <p className="text-base text-slate-400 font-medium">
                Unified Framework for Cosmology, Quantum Mechanics &amp; Emergence
              </p>
            </div>
          </div>
        </header>

        <Tabs value={activeTab} onValueChange={handleTabChange} className="flex-1 flex flex-col min-w-0">
          {/* Two-level navigation */}
          <div className="sticky top-[73px] z-10">
            {/* Level 1: Group buttons */}
            <div className="bg-slate-900 border-b border-slate-800 px-4">
              <div className="flex gap-1 py-1.5 overflow-x-auto scrollbar-hide">
                {tabGroups.map((group, gi) => (
                  <button
                    key={group.label}
                    onClick={() => handleGroupClick(gi)}
                    className={`px-4 py-2 text-sm font-medium rounded-md transition-colors whitespace-nowrap ${
                      gi === activeGroup
                        ? 'bg-indigo-600/20 text-indigo-400 border border-indigo-500/30'
                        : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/50'
                    }`}
                  >
                    {group.label}
                    <span className="ml-1.5 text-xs opacity-60">{group.tabs.length}</span>
                  </button>
                ))}
              </div>
            </div>

            {/* Level 2: Sub-tabs within selected group */}
            <div className="bg-slate-900/50 border-b border-slate-800 px-4 overflow-x-auto scrollbar-hide">
              <TabsList className="bg-transparent gap-0 p-0 h-auto w-max min-w-full">
                {currentGroup.tabs.map((tab) => {
                  const Icon = tab.icon;
                  return (
                    <TabsTrigger
                      key={tab.value}
                      value={tab.value}
                      className="rounded-none border-b-2 border-transparent data-[state=active]:border-indigo-500 data-[state=active]:bg-transparent data-[state=active]:text-indigo-400 data-[state=active]:shadow-none px-4 py-3 text-sm font-medium text-slate-400 hover:text-slate-200 transition-colors"
                    >
                      <Icon size={16} className="mr-1.5" />
                      {tab.label}
                    </TabsTrigger>
                  );
                })}
              </TabsList>
            </div>
          </div>

          <main className="flex-1 overflow-y-auto">
            <div className="max-w-[1400px] mx-auto px-6 py-8">
              <ErrorBoundary>
                <Suspense fallback={
                  <div className="space-y-6 animate-pulse">
                    <div className="bg-slate-900 border border-slate-700 rounded-lg p-6">
                      <div className="h-5 bg-slate-800 rounded w-1/3 mb-3" />
                      <div className="h-3 bg-slate-800 rounded w-2/3" />
                    </div>
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                      {[1, 2, 3].map(i => (
                        <div key={i} className="bg-slate-900 border border-slate-700 rounded-lg p-6">
                          <div className="h-4 bg-slate-800 rounded w-1/2 mb-3" />
                          <div className="h-40 bg-slate-800 rounded" />
                        </div>
                      ))}
                    </div>
                  </div>
                }>
                  <TabsContent value="home"><HomeTab /></TabsContent>
                  <TabsContent value="cosmology"><CosmologyTab /></TabsContent>
                  <TabsContent value="coldspot"><ColdSpotTab /></TabsContent>
                  <TabsContent value="galaxies"><GalaxiesTab /></TabsContent>
                  <TabsContent value="clusters"><ClustersTab /></TabsContent>
                  <TabsContent value="compact"><CompactObjectsTab /></TabsContent>
                  <TabsContent value="seti"><SetiTab /></TabsContent>
                  <TabsContent value="quantum"><QuantumNistTab /></TabsContent>
                  <TabsContent value="biology"><BiologyTab /></TabsContent>
                  <TabsContent value="collapse"><CollapseTab /></TabsContent>
                  <TabsContent value="blackhole"><BlackHoleVisualizerTab /></TabsContent>
                  <TabsContent value="biosandbox"><BioEmergenceSandboxTab /></TabsContent>
                  <TabsContent value="quantumsim"><QuantumSimulatorTab /></TabsContent>
                  <TabsContent value="cambrian"><CambrianSimulationTab /></TabsContent>
                  <TabsContent value="toe"><ToeAssessmentTab /></TabsContent>
                  <TabsContent value="methodology"><MethodologyTab /></TabsContent>
                  <TabsContent value="falsification"><FalsificationTab /></TabsContent>
                  <TabsContent value="hexalogy"><HexalogyTab /></TabsContent>
                  <TabsContent value="truthlibrary"><TruthLibraryTab /></TabsContent>
                  <TabsContent value="crossdomain"><CrossDomainTab /></TabsContent>
                  <TabsContent value="iron"><IronCrossDomainTab /></TabsContent>
                  <TabsContent value="feni"><FeNiBridgeTab /></TabsContent>
                  <TabsContent value="constraints"><ConstraintsTab /></TabsContent>
                  <TabsContent value="derivations"><DerivationsTab /></TabsContent>
                  <TabsContent value="stats"><StatsExportsTab /></TabsContent>
                  <TabsContent value="jwst"><JWSTTab /></TabsContent>
                  <TabsContent value="qgp"><QGPTab /></TabsContent>
                  <TabsContent value="baryogenesis"><BaryogenesisTab /></TabsContent>
                  <TabsContent value="replicator"><ReplicatorChainTab /></TabsContent>
                  <TabsContent value="bitraining"><BITrainingTab /></TabsContent>
                  <TabsContent value="dimensiontower"><DimensionTowerTab /></TabsContent>
                  <TabsContent value="genesis"><GenesisGeometryTab /></TabsContent>
                  <TabsContent value="warpbubble"><WarpBubbleTab /></TabsContent>
                  <TabsContent value="propulsion"><PropulsionTab /></TabsContent>
                  <TabsContent value="paper"><PaperTab /></TabsContent>
                  <TabsContent value="references"><ReferencesTab /></TabsContent>
                </Suspense>
              </ErrorBoundary>
            </div>
          </main>
        </Tabs>
      </div>
    </ParameterProvider>
  );
}
