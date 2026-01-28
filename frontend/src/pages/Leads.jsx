import { useEffect, useState } from 'react'
import { crmService } from '../services/crmService'
import { Plus, Search, Edit, Trash2, UserPlus, TrendingUp } from 'lucide-react'
import toast from 'react-hot-toast'
import LeadModal from '../components/LeadModal'

const Leads = () => {
  const [leads, setLeads] = useState([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [isModalOpen, setIsModalOpen] = useState(false)
  const [selectedLead, setSelectedLead] = useState(null)

  useEffect(() => {
    loadLeads()
  }, [])

  const loadLeads = async () => {
    try {
      const data = await crmService.getLeads()
      setLeads(data)
    } catch (error) {
      toast.error('Failed to load leads')
    } finally {
      setLoading(false)
    }
  }

  const handleConvert = async (id) => {
    try {
      await crmService.convertLead(id)
      toast.success('Lead converted to customer successfully')
      loadLeads()
    } catch (error) {
      toast.error('Failed to convert lead')
    }
  }

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this lead?')) return

    try {
      await crmService.deleteLead(id)
      toast.success('Lead deleted successfully')
      loadLeads()
    } catch (error) {
      toast.error('Failed to delete lead')
    }
  }

  const handleEdit = (lead) => {
    setSelectedLead(lead)
    setIsModalOpen(true)
  }

  const handleModalClose = () => {
    setIsModalOpen(false)
    setSelectedLead(null)
    loadLeads()
  }

  const filteredLeads = leads.filter(
    (lead) =>
      lead.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      lead.email.toLowerCase().includes(searchTerm.toLowerCase())
  )

  const getStatusColor = (status) => {
    switch (status) {
      case 'new':
        return 'bg-blue-100 text-blue-800'
      case 'contacted':
        return 'bg-yellow-100 text-yellow-800'
      case 'qualified':
        return 'bg-green-100 text-green-800'
      case 'converted':
        return 'bg-purple-100 text-purple-800'
      case 'lost':
        return 'bg-red-100 text-red-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  const getScoreColor = (score) => {
    if (score >= 75) return 'text-green-600'
    if (score >= 50) return 'text-yellow-600'
    return 'text-red-600'
  }

  if (loading) {
    return <div className="text-center py-12">Loading leads...</div>
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Leads</h1>
          <p className="mt-1 text-sm text-gray-600">Manage and track your sales leads</p>
        </div>
        <button
          onClick={() => setIsModalOpen(true)}
          className="flex items-center px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700"
        >
          <Plus className="h-5 w-5 mr-2" />
          Add Lead
        </button>
      </div>

      {/* Search */}
      <div className="bg-white rounded-lg shadow p-4">
        <div className="relative">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
          <input
            type="text"
            placeholder="Search leads..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
          />
        </div>
      </div>

      {/* Leads Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filteredLeads.length === 0 ? (
          <div className="col-span-full text-center py-12 text-gray-500">No leads found</div>
        ) : (
          filteredLeads.map((lead) => (
            <div key={lead.id} className="bg-white rounded-lg shadow p-6 hover:shadow-md transition-shadow">
              <div className="flex items-start justify-between mb-4">
                <div className="flex items-center">
                  <div className="h-12 w-12 rounded-full bg-primary-100 flex items-center justify-center">
                    <UserPlus className="h-6 w-6 text-primary-600" />
                  </div>
                  <div className="ml-3">
                    <h3 className="text-lg font-semibold text-gray-900">{lead.name}</h3>
                    <p className="text-sm text-gray-500">{lead.company || 'No company'}</p>
                  </div>
                </div>
                <div className="flex items-center space-x-2">
                  <button
                    onClick={() => handleEdit(lead)}
                    className="text-gray-400 hover:text-primary-600"
                  >
                    <Edit className="h-4 w-4" />
                  </button>
                  <button
                    onClick={() => handleDelete(lead.id)}
                    className="text-gray-400 hover:text-red-600"
                  >
                    <Trash2 className="h-4 w-4" />
                  </button>
                </div>
              </div>

              <div className="space-y-2 mb-4">
                <div className="text-sm text-gray-600">
                  <span className="font-medium">Email:</span> {lead.email}
                </div>
                {lead.phone && (
                  <div className="text-sm text-gray-600">
                    <span className="font-medium">Phone:</span> {lead.phone}
                  </div>
                )}
                <div className="text-sm text-gray-600">
                  <span className="font-medium">Source:</span> {lead.source}
                </div>
              </div>

              <div className="flex items-center justify-between mb-4">
                <span
                  className={`px-2 py-1 text-xs font-semibold rounded-full ${getStatusColor(lead.status)}`}
                >
                  {lead.status}
                </span>
                <div className="flex items-center">
                  <TrendingUp className="h-4 w-4 mr-1" />
                  <span className={`text-sm font-bold ${getScoreColor(lead.ai_score)}`}>
                    {lead.ai_score.toFixed(0)}
                  </span>
                </div>
              </div>

              {lead.expected_value > 0 && (
                <div className="text-sm text-gray-600 mb-4">
                  <span className="font-medium">Expected Value:</span> ${lead.expected_value.toLocaleString()}
                </div>
              )}

              {lead.status !== 'converted' && (
                <button
                  onClick={() => handleConvert(lead.id)}
                  className="w-full mt-4 px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 text-sm font-medium"
                >
                  Convert to Customer
                </button>
              )}
            </div>
          ))
        )}
      </div>

      <LeadModal isOpen={isModalOpen} onClose={handleModalClose} lead={selectedLead} />
    </div>
  )
}

export default Leads
