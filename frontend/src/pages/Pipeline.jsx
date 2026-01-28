import { useEffect, useState } from 'react'
import { DragDropContext, Droppable, Draggable } from 'react-beautiful-dnd'
import { crmService } from '../services/crmService'
import { Plus, DollarSign } from 'lucide-react'
import toast from 'react-hot-toast'
import PipelineDealModal from '../components/PipelineDealModal'

const PIPELINE_STAGES = [
  { id: 'new_lead', name: 'New Lead', color: 'bg-blue-100 text-blue-800' },
  { id: 'contacted', name: 'Contacted', color: 'bg-yellow-100 text-yellow-800' },
  { id: 'proposal', name: 'Proposal', color: 'bg-purple-100 text-purple-800' },
  { id: 'negotiation', name: 'Negotiation', color: 'bg-orange-100 text-orange-800' },
  { id: 'closed', name: 'Closed', color: 'bg-green-100 text-green-800' },
]

const Pipeline = () => {
  const [deals, setDeals] = useState([])
  const [loading, setLoading] = useState(true)
  const [isModalOpen, setIsModalOpen] = useState(false)
  const [selectedDeal, setSelectedDeal] = useState(null)

  useEffect(() => {
    loadDeals()
  }, [])

  const loadDeals = async () => {
    try {
      const data = await crmService.getPipelineDeals()
      setDeals(data)
    } catch (error) {
      toast.error('Failed to load pipeline deals')
    } finally {
      setLoading(false)
    }
  }

  const handleDragEnd = async (result) => {
    if (!result.destination) return

    const { draggableId, destination } = result
    const deal = deals.find((d) => d.id === parseInt(draggableId))

    if (deal && deal.stage !== destination.droppableId) {
      try {
        await crmService.updatePipelineDeal(deal.id, { stage: destination.droppableId })
        toast.success('Deal moved successfully')
        loadDeals()
      } catch (error) {
        toast.error('Failed to update deal')
      }
    }
  }

  const getDealsByStage = (stageId) => {
    return deals.filter((deal) => deal.stage === stageId)
  }

  const calculateStageRevenue = (stageId) => {
    return getDealsByStage(stageId).reduce(
      (sum, deal) => sum + deal.expected_revenue * (deal.probability / 100),
      0
    )
  }

  const handleEdit = (deal) => {
    setSelectedDeal(deal)
    setIsModalOpen(true)
  }

  const handleModalClose = () => {
    setIsModalOpen(false)
    setSelectedDeal(null)
    loadDeals()
  }

  if (loading) {
    return <div className="text-center py-12">Loading pipeline...</div>
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Sales Pipeline</h1>
          <p className="mt-1 text-sm text-gray-600">Manage your sales deals with drag-and-drop</p>
        </div>
        <button
          onClick={() => setIsModalOpen(true)}
          className="flex items-center px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700"
        >
          <Plus className="h-5 w-5 mr-2" />
          Add Deal
        </button>
      </div>

      <DragDropContext onDragEnd={handleDragEnd}>
        <div className="grid grid-cols-1 lg:grid-cols-5 gap-4">
          {PIPELINE_STAGES.map((stage) => {
            const stageDeals = getDealsByStage(stage.id)
            const stageRevenue = calculateStageRevenue(stage.id)

            return (
              <div key={stage.id} className="bg-gray-50 rounded-lg p-4">
                <div className="mb-4">
                  <div className="flex items-center justify-between mb-2">
                    <h3 className="font-semibold text-gray-900">{stage.name}</h3>
                    <span className="text-xs text-gray-500">{stageDeals.length}</span>
                  </div>
                  <div className="flex items-center text-sm text-gray-600">
                    <DollarSign className="h-4 w-4 mr-1" />
                    <span>${stageRevenue.toLocaleString(undefined, { maximumFractionDigits: 0 })}</span>
                  </div>
                </div>

                <Droppable droppableId={stage.id}>
                  {(provided, snapshot) => (
                    <div
                      ref={provided.innerRef}
                      {...provided.droppableProps}
                      className={`min-h-[200px] space-y-2 ${
                        snapshot.isDraggingOver ? 'bg-primary-50' : ''
                      }`}
                    >
                      {stageDeals.map((deal, index) => (
                        <Draggable key={deal.id} draggableId={deal.id.toString()} index={index}>
                          {(provided, snapshot) => (
                            <div
                              ref={provided.innerRef}
                              {...provided.draggableProps}
                              {...provided.dragHandleProps}
                              onClick={() => handleEdit(deal)}
                              className={`bg-white rounded-lg shadow p-4 cursor-move hover:shadow-md transition-shadow ${
                                snapshot.isDragging ? 'shadow-lg' : ''
                              }`}
                            >
                              <h4 className="font-medium text-gray-900 mb-2">{deal.title}</h4>
                              <div className="space-y-1 text-sm">
                                <div className="flex justify-between">
                                  <span className="text-gray-600">Revenue:</span>
                                  <span className="font-semibold text-gray-900">
                                    ${deal.expected_revenue.toLocaleString()}
                                  </span>
                                </div>
                                <div className="flex justify-between">
                                  <span className="text-gray-600">Probability:</span>
                                  <span className="font-semibold text-gray-900">{deal.probability}%</span>
                                </div>
                                {deal.customer_id && (
                                  <div className="text-xs text-gray-500 mt-2">Customer ID: {deal.customer_id}</div>
                                )}
                              </div>
                            </div>
                          )}
                        </Draggable>
                      ))}
                      {provided.placeholder}
                    </div>
                  )}
                </Droppable>
              </div>
            )
          })}
        </div>
      </DragDropContext>

      <PipelineDealModal isOpen={isModalOpen} onClose={handleModalClose} deal={selectedDeal} />
    </div>
  )
}

export default Pipeline
