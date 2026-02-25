import { useState, lazy, Suspense } from 'react';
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
} from 'lucide-react';
import { ParameterProvider } from './contexts/ParameterContext';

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
      { value: 'jwst', label: 'JWST', icon: Star },
    ],
  },
  {
    label: 'Gravity',
    tabs: [
      { value: 'galaxies', label: 'Galaxies', icon: Orbit },
      { value: 'clusters', label: 'Clusters', icon: Network },
      { value: 'compact', label: 'Compact Objects', icon: CircleDot },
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
    ],
  },
  {
    label: 'Analysis',
    tabs: [
      { value: 'derivations', label: 'Derivations & Math', icon: FunctionSquare },
      { value: 'stats', label: 'Stats & Exports', icon: BarChart3 },
      { value: 'paper', label: 'Paper', icon: FileText },
      { value: 'references', label: 'References', icon: BookOpen },
    ],
  },
];

export default function App() {
  const [activeTab, setActiveTab] = useState('home');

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

        <Tabs value={activeTab} onValueChange={setActiveTab} className="flex-1 flex flex-col min-w-0">
          {/* Tab Navigation with groups */}
          <div className="bg-slate-900/50 border-b border-slate-800 px-4 sticky top-[73px] z-10">
            <div className="overflow-x-auto">
              <TabsList className="bg-transparent gap-0 p-0 h-auto">
                {tabGroups.map((group, gi) => (
                  <span key={group.label} className="inline-flex items-center">
                    {gi > 0 && (
                      <span className="mx-1 w-px h-5 bg-slate-700/50 inline-block" />
                    )}
                    {group.tabs.map((tab) => {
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
                  </span>
                ))}
              </TabsList>
            </div>
          </div>

          <main className="flex-1 overflow-y-auto">
            <div className="max-w-[1400px] mx-auto px-6 py-8">
              <Suspense fallback={<div className="text-center py-20 text-slate-400">Loading...</div>}>
                <TabsContent value="home"><HomeTab /></TabsContent>
                <TabsContent value="cosmology"><CosmologyTab /></TabsContent>
                <TabsContent value="galaxies"><GalaxiesTab /></TabsContent>
                <TabsContent value="clusters"><ClustersTab /></TabsContent>
                <TabsContent value="compact"><CompactObjectsTab /></TabsContent>
                <TabsContent value="quantum"><QuantumNistTab /></TabsContent>
                <TabsContent value="biology"><BiologyTab /></TabsContent>
                <TabsContent value="collapse"><CollapseTab /></TabsContent>
                <TabsContent value="blackhole"><BlackHoleVisualizerTab /></TabsContent>
                <TabsContent value="biosandbox"><BioEmergenceSandboxTab /></TabsContent>
                <TabsContent value="quantumsim"><QuantumSimulatorTab /></TabsContent>
                <TabsContent value="cambrian"><CambrianSimulationTab /></TabsContent>
                <TabsContent value="derivations"><DerivationsTab /></TabsContent>
                <TabsContent value="stats"><StatsExportsTab /></TabsContent>
                <TabsContent value="jwst"><JWSTTab /></TabsContent>
                <TabsContent value="qgp"><QGPTab /></TabsContent>
                <TabsContent value="baryogenesis"><BaryogenesisTab /></TabsContent>
                <TabsContent value="replicator"><ReplicatorChainTab /></TabsContent>
                <TabsContent value="paper"><PaperTab /></TabsContent>
                <TabsContent value="references"><ReferencesTab /></TabsContent>
              </Suspense>
            </div>
          </main>
        </Tabs>
      </div>
    </ParameterProvider>
  );
}
