import { useState } from 'react';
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
  Flame,
  Scale,
  Link,
  BookOpen,
  Star,
} from 'lucide-react';
import { ParameterProvider } from './contexts/ParameterContext';
import ParameterSidebar from './components/ParameterSidebar';
import HomeTab from './components/tabs/HomeTab';
import CosmologyTab from './components/tabs/CosmologyTab';
import GalaxiesTab from './components/tabs/GalaxiesTab';
import ClustersTab from './components/tabs/ClustersTab';
import CompactObjectsTab from './components/tabs/CompactObjectsTab';
import QuantumNistTab from './components/tabs/QuantumNistTab';
import BiologyTab from './components/tabs/BiologyTab';
import CollapseTab from './components/tabs/CollapseTab';
import BlackHoleVisualizerTab from './components/tabs/BlackHoleVisualizerTab';
import BioEmergenceSandboxTab from './components/tabs/BioEmergenceSandboxTab';
import QuantumSimulatorTab from './components/tabs/QuantumSimulatorTab';
import StatsExportsTab from './components/tabs/StatsExportsTab';
import QGPTab from './components/tabs/QGPTab';
import BaryogenesisTab from './components/tabs/BaryogenesisTab';
import ReplicatorChainTab from './components/tabs/ReplicatorChainTab';
import ReferencesTab from './components/tabs/ReferencesTab';
import JWSTTab from './components/tabs/JWSTTab';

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
    label: 'Quantum',
    tabs: [
      { value: 'quantum', label: 'Quantum & NIST', icon: Atom },
      { value: 'qgp', label: 'QGP', icon: Flame },
      { value: 'baryogenesis', label: 'Baryogenesis', icon: Scale },
    ],
  },
  {
    label: 'Emergence',
    tabs: [
      { value: 'biology', label: 'Biology', icon: Dna },
      { value: 'replicator', label: 'Replicator Chain', icon: Link },
    ],
  },
  {
    label: 'Strong-field',
    tabs: [
      { value: 'collapse', label: 'Collapse', icon: FlaskConical },
      { value: 'blackhole', label: '3D Black Hole', icon: Box },
      { value: 'biosandbox', label: 'Bio Sandbox', icon: Bug },
      { value: 'quantumsim', label: 'Quantum Sim', icon: Waves },
    ],
  },
  {
    label: 'Meta',
    tabs: [
      { value: 'stats', label: 'Stats & Exports', icon: BarChart3 },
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
              <h1 className="text-xl font-bold tracking-tight">
                WPOpenClaw / BRT: Bounded Resonance Theory
              </h1>
              <p className="text-xs text-slate-400 font-medium">
                Unified Framework for Cosmology, Quantum Mechanics &amp; Emergence
              </p>
            </div>
          </div>
        </header>

        {/* Sidebar + Main Content */}
        <div className="flex-1 flex overflow-hidden">
          <ParameterSidebar activeTab={activeTab} />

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
                            className="rounded-none border-b-2 border-transparent data-[state=active]:border-indigo-500 data-[state=active]:bg-transparent data-[state=active]:text-indigo-400 data-[state=active]:shadow-none px-3 py-2.5 text-xs font-medium text-slate-400 hover:text-slate-200 transition-colors"
                          >
                            <Icon size={14} className="mr-1.5" />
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
              <div className="max-w-[1400px] mx-auto px-6 py-6">
                <TabsContent value="home"><HomeTab /></TabsContent>
                <TabsContent value="cosmology"><CosmologyTab /></TabsContent>
                <TabsContent value="jwst"><JWSTTab /></TabsContent>
                <TabsContent value="galaxies"><GalaxiesTab /></TabsContent>
                <TabsContent value="clusters"><ClustersTab /></TabsContent>
                <TabsContent value="compact"><CompactObjectsTab /></TabsContent>
                <TabsContent value="quantum"><QuantumNistTab /></TabsContent>
                <TabsContent value="biology"><BiologyTab /></TabsContent>
                <TabsContent value="qgp"><QGPTab /></TabsContent>
                <TabsContent value="baryogenesis"><BaryogenesisTab /></TabsContent>
                <TabsContent value="replicator"><ReplicatorChainTab /></TabsContent>
                <TabsContent value="collapse"><CollapseTab /></TabsContent>
                <TabsContent value="blackhole"><BlackHoleVisualizerTab /></TabsContent>
                <TabsContent value="biosandbox"><BioEmergenceSandboxTab /></TabsContent>
                <TabsContent value="quantumsim"><QuantumSimulatorTab /></TabsContent>
                <TabsContent value="stats"><StatsExportsTab /></TabsContent>
                <TabsContent value="references"><ReferencesTab /></TabsContent>
              </div>
            </main>
          </Tabs>
        </div>
      </div>
    </ParameterProvider>
  );
}
